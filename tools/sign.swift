// Signs index.json with the publisher's private key (kept outside this repository).
// Usage: swift tools/sign.swift [path to key]   (default: ~/.config/abl/part-packs-signing.key)
import CryptoKit
import Foundation
let keyPath = CommandLine.arguments.count > 1 ? CommandLine.arguments[1] : NSString(string: "~/.config/abl/part-packs-signing.key").expandingTildeInPath
guard let b64 = try? String(contentsOfFile: keyPath, encoding: .utf8), let raw = Data(base64Encoded: b64.trimmingCharacters(in: .whitespacesAndNewlines)),
      let key = try? Curve25519.Signing.PrivateKey(rawRepresentation: raw) else { print("No signing key at \(keyPath)"); exit(1) }
let index = try Data(contentsOf: URL(fileURLWithPath: "index.json"))
let sig = try key.signature(for: index)
try (sig.base64EncodedString() + "\n").write(toFile: "index.json.sig", atomically: true, encoding: .utf8)
print("Signed with public key \(key.publicKey.rawRepresentation.base64EncodedString())")
