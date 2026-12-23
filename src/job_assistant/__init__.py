def main() -> None:
    companies = ["Google", "Spotify", "Trivago"]  
    name = "Olcay"              # const/let yok
    skills = ["React", "NestJS"]
    remote = True               # True, False, None büyük harfle
    print(f"{name}: {len(skills)} beceri, ilk: {skills[0]}")   # template string yerine f"..."
    print(skills[-1])           # son eleman
    for company in companies:      # for in
        print(company)