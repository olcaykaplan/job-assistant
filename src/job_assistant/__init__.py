from .jobs import find_job


def main() -> None:
    companies = ["Google", "Spotify", "Trivago"]
    name = "Olcay"              # const/let yok
    skills = ["React", "NestJS"]
    remote = True
    try:
        print(find_job("Google"))
    except ValueError as err:
        print(f"Hata: {err}")

    try:
        print(find_job("Amazon"))
    except ValueError as err:
        print(f"Hata: {err}")
