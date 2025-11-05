# ---------- ABSTRACTION DEMO ----------
# Users only call send_email(); internal plumbing is hidden.

class EmailService:
    # ---- INTERNAL (PRIVATE-LIKE) HELPERS ----
    # single underscore = “for internal use only”
    def _connect(self):
        print("Connecting to an email server")

    def _authenticate(self):
        print("Authenticating...")

    def _disconnect(self):
        print("Disconnecting from email server...")

    # ---- PUBLIC FACADE ----
    def send_email(self):
        # orchestrates the whole workflow; caller sees only this method
        self._connect()
        self._authenticate()   # fixed: add parentheses to actually call
        print("Sending Email...")
        self._disconnect()


# ---------- USAGE ----------
# Client code only knows “send an email”; internals are invisible
email = EmailService()
email.send_email()   # single call triggers entire internal pipeline
