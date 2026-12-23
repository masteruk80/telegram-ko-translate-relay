import os

from dotenv import load_dotenv


BASE_REQUIRED_KEYS = [
    "TELEGRAM_API_ID",
    "TELEGRAM_API_HASH",
    "TELEGRAM_PHONE",
    "TELEGRAM_CHANNEL",
]

KAKAO_REQUIRED_KEYS = [
    "KAKAO_REST_API_KEY",
    "KAKAO_REDIRECT_URI",
    "KAKAO_ACCESS_TOKEN",
    "KAKAO_REFRESH_TOKEN",
]

TELEGRAM_TARGET_KEYS = [
    "TELEGRAM_TARGET_CHANNEL",
]

OPTIONAL_KEYS = [
    "TRANSLATOR_PROVIDER",
    "GEMINI_MODEL",
    "DEEPL_API_URL",
    "KAKAO_CLIENT_SECRET",
    "KAKAO_JAVASCRIPT_KEY",
    "POLL_SECONDS",
    "MIN_TEXT_LENGTH",
    "SEND_EXISTING_ON_FIRST_RUN",
    "SEND_TO_KAKAO",
    "SEND_TO_TELEGRAM",
    "TELEGRAM_TEXT_LIMIT",
    "KAKAO_TEXT_LIMIT",
    "DEEPL_CHUNK_LIMIT",
    "KAKAO_IMAGE_PREVIEW_SIZE",
]


def env_bool(key, default=False):
    value = os.getenv(key, "").strip().lower()
    if not value:
        return default
    return value in {"1", "true", "yes", "y", "on"}


def status_for(key):
    value = os.getenv(key, "").strip()
    if not value:
        return "missing"
    return f"set ({len(value)} chars)"


def main():
    load_dotenv()

    send_to_kakao = env_bool("SEND_TO_KAKAO", True)
    send_to_telegram = env_bool("SEND_TO_TELEGRAM", False)
    provider = os.getenv("TRANSLATOR_PROVIDER", "auto").strip().lower()

    required_keys = list(BASE_REQUIRED_KEYS)
    if provider == "gemini" or (
        provider == "auto"
        and not os.getenv("DEEPL_API_KEY", "").strip()
        and os.getenv("GEMINI_API_KEY", "").strip()
    ):
        required_keys.append("GEMINI_API_KEY")
    else:
        required_keys.append("DEEPL_API_KEY")

    if send_to_telegram:
        required_keys.extend(TELEGRAM_TARGET_KEYS)
    if send_to_kakao:
        required_keys.extend(KAKAO_REQUIRED_KEYS)

    optional_keys = list(OPTIONAL_KEYS)
    for k in ("DEEPL_API_KEY", "GEMINI_API_KEY"):
        if k not in required_keys:
            optional_keys.append(k)
    if not send_to_telegram:
        optional_keys.extend(TELEGRAM_TARGET_KEYS)
    if not send_to_kakao:
        optional_keys.extend(KAKAO_REQUIRED_KEYS)

    missing = []
    print("Required settings:")
    for key in required_keys:
        status = status_for(key)
        print(f"- {key}: {status}")
        if status == "missing":
            missing.append(key)

    print()
    print("Optional settings:")
    for key in optional_keys:
        print(f"- {key}: {status_for(key)}")

    if missing:
        print()
        print("Missing required settings:")
        for key in missing:
            print(f"- {key}")
        raise SystemExit(1)

    print()
    print(".env looks ready. Secret values were not printed.")


if __name__ == "__main__":
    main()
