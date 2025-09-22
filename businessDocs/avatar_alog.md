# Deterministic Avatar Identifier Algorithm

## Objective

Create a system that converts a user's email into a **consistent, privacy‑friendly identifier** (e.g., `SwiftPacket123`) and optionally a **visual avatar**. This ensures the same email always maps to the same name/avatar, which is critical for leaderboards and dashboards in the **Cloud Latency League**.

---

## Problem

* Users log in with their email, but we cannot display emails directly (privacy + GDPR/CCPA).
* We need a repeatable way to generate **anonymous identifiers** and/or **avatars**.
* Identifiers must be **stable** (always the same for the same user) and **unique enough** to avoid collisions.

---

## Solution Approaches

### 1. Text Identifiers (e.g., `SwiftPacket123`)

* Generate names using **Adjective + Noun + Number** format.
* Use a **hash function** on the email to ensure deterministic results.
* Example word lists:

  * **Adjectives**: Swift, Brave, Lucky, Fast, Clever, Mighty, Silent, Wild
  * **Nouns**: Packet, Stream, Rocket, Cloud, Falcon, Tiger, Photon, Glider
* Numbers: 0–999 (3 digits padded, e.g., `007`).

### 2. Visual Avatars

* Use **DiceBear Avatars** (open‑source) or a similar library.
* Provide a **seed string** (e.g., hash of the email) so each user gets a consistent avatar.
* Example DiceBear API URL:

  ```
  https://api.dicebear.com/7.x/bottts/svg?seed=<HASHED_EMAIL>
  ```
* This ensures:

  * Same email → same avatar.
  * Emails are never exposed directly (use hash as seed).

---

## Algorithm Design (Text Identifiers)

1. Take user’s email.
2. Hash it with SHA‑256.
3. Convert parts of the hash into integers.
4. Use modular arithmetic to map to:

   * One adjective (from list).
   * One noun (from list).
   * One number (0–999).
5. Combine into identifier: `AdjectiveNounNumber`.

---

## Python Example

```python
import hashlib

adjectives = ["Swift", "Brave", "Lucky", "Fast", "Clever", "Mighty", "Silent", "Wild"]
nouns = ["Packet", "Stream", "Rocket", "Cloud", "Falcon", "Tiger", "Photon", "Glider"]

def email_to_identifier(email: str) -> str:
    digest = hashlib.sha256(email.lower().encode()).hexdigest()
    adj_index = int(digest[:2], 16) % len(adjectives)
    noun_index = int(digest[2:4], 16) % len(nouns)
    number = int(digest[4:8], 16) % 1000
    return f"{adjectives[adj_index]}{nouns[noun_index]}{number:03d}"

# Example
print(email_to_identifier("test@example.com"))
print(email_to_identifier("another@example.com"))
print(email_to_identifier("test@example.com"))  # Always the same
```

---

## Integration Notes for Cloud Latency League

* **Where to use**:

  * Leaderboards: display identifier + points.
  * Dashboard: highlight user’s identifier and avatar.
* **Storage**:

  * Store the email in **Cognito** (for login).
  * Store only the **identifier + hashed email** in **DynamoDB** for leaderboard display.
* **Privacy**:

  * Never expose real emails.
  * Allow GDPR deletion (remove mapping on request).
* **Scalability**:

  * Word lists can be expanded (e.g., 1,000 adjectives × 1,000 nouns × 1,000 numbers = 1B combos).
  * Collisions are highly unlikely but can be checked at insertion time.

---

## Example User Flow

1. User signs up with `test@example.com`.
2. System generates:

   * Identifier: `SwiftPacket123`
   * Avatar: `https://api.dicebear.com/7.x/bottts/svg?seed=<hash>`
3. Dashboard shows:

   * Rank | Identifier | Points | Avatar
4. User sees their own identifier highlighted in UI.

---

## Next Steps

* Developer implements `email_to_identifier()` service function.
* Integrate DiceBear (or similar) into frontend for avatars.
* Add unit tests to ensure deterministic output.

---

**Result:** Every user gets a consistent, anonymous, fun identity across races, improving privacy and engagement.
