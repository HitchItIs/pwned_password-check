import hashlib


def get_hash(password):
    if isinstance(password, str):
        password = password.encode("utf-8")
    return hashlib.sha1(password).hexdigest().upper()


def slicer(hash_wert):
    prefix = hash_wert[:5]
    suffix = hash_wert[5:]
    return prefix, suffix


def zero_buffer(buffer):
    """Overwrite a mutable bytearray in place as best-effort cleanup."""
    if not isinstance(buffer, bytearray):
        raise TypeError("buffer must be a bytearray")

    for index in range(len(buffer)):
        buffer[index] = 0
