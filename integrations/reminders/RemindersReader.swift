import AppKit
import Darwin
import EventKit
import Foundation

struct ReaderError: Error, LocalizedError {
    let message: String
    var errorDescription: String? { message }
}

struct TaskRecord: Encodable {
    let id: String
    let list: String
    let title: String
    let due: String?
    let priority: Int
}

struct Snapshot: Encodable {
    let capturedAt: Date
    let lists: [String]
    let tasks: [TaskRecord]
}

final class RemindersReader {
    private let store = EKEventStore()

    var hasAccess: Bool {
        EKEventStore.authorizationStatus(for: .reminder) == .fullAccess
    }

    func authorize() async throws {
        guard try await store.requestFullAccessToReminders() else {
            throw ReaderError(message: "Allow Reminders access in System Settings → Privacy & Security → Reminders.")
        }
    }

    func snapshot(for listNames: [String]) async throws -> Snapshot {
        guard hasAccess else {
            throw ReaderError(message: "Run the helper with authorize from your Mac before running a snapshot.")
        }
        guard !listNames.isEmpty, Set(listNames).count == listNames.count else {
            throw ReaderError(message: "Provide the exact name of each Exchange list once.")
        }

        // Exclude local and iCloud lists even when their names match.
        let exchangeLists = store.calendars(for: .reminder).filter { $0.source.sourceType == .exchange }
        let selected = try listNames.map { name in
            let matches = exchangeLists.filter { $0.title == name }
            guard matches.count == 1, let match = matches.first else {
                throw ReaderError(message: "Expected one Exchange list named '\(name)'; found \(matches.count).")
            }
            return match
        }
        guard Set(selected.map { $0.source.sourceIdentifier }).count == 1 else {
            throw ReaderError(message: "The selected lists belong to different Exchange accounts.")
        }

        let predicate = store.predicateForReminders(in: selected)
        let reminders: [EKReminder] = try await withCheckedThrowingContinuation { continuation in
            store.fetchReminders(matching: predicate) { result in
                guard let result else {
                    continuation.resume(throwing: ReaderError(message: "Reminders could not read the selected lists."))
                    return
                }
                continuation.resume(returning: result)
            }
        }
        let tasks = reminders.filter { !$0.isCompleted }.map { reminder in
            TaskRecord(
                id: reminder.calendarItemIdentifier,
                list: reminder.calendar.title,
                title: reminder.title,
                due: Self.dueDate(reminder.dueDateComponents),
                priority: reminder.priority
            )
        }
        return Snapshot(capturedAt: Date(), lists: listNames, tasks: tasks)
    }

    private static func dueDate(_ components: DateComponents?) -> String? {
        guard let components,
              let year = components.year, let month = components.month, let day = components.day else {
            return nil
        }
        return String(format: "%04d-%02d-%02d", year, month, day)
    }
}

@main
struct JarvisReminders {
    @MainActor
    static func main() async {
        let arguments = Array(CommandLine.arguments.dropFirst())
        let reader = RemindersReader()
        let openedAsApp = arguments.isEmpty
        if openedAsApp {
            NSApplication.shared.setActivationPolicy(.regular)
            NSApplication.shared.activate(ignoringOtherApps: true)
        }
        do {
            switch arguments.first {
            case "status":
                print(reader.hasAccess ? "authorized" : "permission-required")
            case "authorize", nil:
                if !reader.hasAccess {
                    try await reader.authorize()
                }
                print("authorized")
            case "snapshot":
                let snapshot = try await reader.snapshot(for: Array(arguments.dropFirst()))
                let encoder = JSONEncoder()
                encoder.dateEncodingStrategy = .iso8601
                encoder.outputFormatting = [.sortedKeys]
                FileHandle.standardOutput.write(try encoder.encode(snapshot))
                print()
            default:
                throw ReaderError(message: "Usage: JarvisReminders status | authorize | snapshot LIST [LIST ...]")
            }
        } catch {
            FileHandle.standardError.write(Data((error.localizedDescription + "\n").utf8))
            if openedAsApp {
                let alert = NSAlert()
                alert.messageText = "Jarvis couldn’t open Reminders access"
                alert.informativeText = error.localizedDescription
                alert.runModal()
            }
            exit(1)
        }
    }
}
