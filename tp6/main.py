def load_plans(file_name):
    programs = {}
    f = open(file_name,"r")
    for ligne in f:
        ligne = ligne.strip()
        champs = ligne.split(";")
        program = champs[0]
        member = champs[1]
        activities = champs[2].split("|")
        status = champs[3] == "True"
        suivi = [member, activities, status]
        if program not in programs:
            programs[program] = []
        programs[program].append(suivi)
    f.close()
    return programs
def display_plans(programs):
    for program in programs:
        print("\nProgramme :", program)
        for suivi in programs[program]:
            print("Nom du membre :", suivi[0])
            print("Activites :", suivi[1])
            print("Statut de validation :", suivi[2])
            
def add_plan(programs, program_name, member, activities, status):
    if program_name not in programs:
        programs[program_name] = []
    suivi = [member, activities, status]
    programs[program_name].append(suivi)
def search_member(programs, name):
    trouve = False
    for program in programs:
        for suivi in programs[program]:
            if suivi[0] == name:
                print("\nProgramme :", program)
                print("Activites :", suivi[1])
                print("Statut :", suivi[2])
                trouve = True
    if trouve == False:
        print("Member not found")
def validate_plan(programs, program_name, name):
    if program_name in programs:
        for suivi in programs[program_name]:
            if suivi[0] == name:
                suivi[2] = True
                print("Plan validated")
                return
    print("Member not found")
    
def count_activities(programs):
    result = {}
    for program in programs:
        total = 0
        for suivi in programs[program]:
            total = total + len(suivi[1])
        result[program] = total
    return result

def main():
    programs = load_plans("FitnessPlans.txt")
    print("\n TOUS LES SUIVIS")
    display_plans(programs)
    print("\nAJOUTER UN SUIVI")
    program_name = input("Nom du programme : ")
    member = input("Nom du membre : ")
    activities = input("Activites (separees par |) : ")
    activities = activities.split("|")
    status_text = input("Statut (True/False) : ")
    status = status_text == "True"
    add_plan(programs, program_name, member, activities, status)
    print("Suivi ajoute avec succes !")
    print("\nRECHERCHER UN MEMBRE")
    name = input("Nom du membre a rechercher : ")
    search_member(programs, name)
    print("\nVALIDER UN SUIVI")
    program_name = input("Nom du programme : ")
    name = input("Nom du membre : ")
    validate_plan(programs, program_name, name)
    print("\nCOMPTER LES ACTIVITES ")
    result = count_activities(programs)
    for program in result:
        print(program, ":", result[program])
        
if __name__ == "__main__":
    main()
