from django.contrib.auth.hashers import Argon2PasswordHasher


class LowMemoryArgon2PasswordHasher(Argon2PasswordHasher):
    """Argon2id at OWASP's minimum cost: 19 MiB instead of Django's 100 MiB.

    Existing hashes still verify and are rewritten with these values on next login.
    """

    time_cost = 2
    memory_cost = 19 * 1024  # KiB
    parallelism = 1
