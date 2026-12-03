"""Saves your Alpaca PAPER keys to ~/.tradingbot.env (works on Windows, Mac, Linux).

    python -m bot.setup_keys
"""
import getpass, os


def main():
    path = os.path.expanduser("~/.tradingbot.env")
    key = input("Alpaca PAPER API key ID: ").strip()
    secret = getpass.getpass("Alpaca PAPER secret key (hidden while you paste): ").strip()
    with open(path, "w") as f:
        f.write(f"APCA_API_KEY_ID={key}\nAPCA_API_SECRET_KEY={secret}\n")
    print(f"saved to {path}")


if __name__ == "__main__":
    main()
