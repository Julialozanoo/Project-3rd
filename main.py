from pyscript import document

def check_eligibility():
    registered = document.getElementById("registered").value
    medical = document.getElementById("medical").value
    grade_value = document.getElementById("grade").value
    section = document.getElementById("section").value
    result = document.getElementById("result")

    result.innerHTML = ""

    if registered == "":
        result.innerHTML = "Please select if you are registered online."
        return

    if registered == "No":
        result.innerHTML = "Please register online to join the Intramurals."
        return

    if medical == "":
        result.innerHTML = "Please select your medical clearance status."
        return

    if medical == "No":
        result.innerHTML = "Please secure a medical clearance."
        return

    if grade_value == "" or section == "":
        result.innerHTML = "Please select your grade level and section."
        return

    grade = int(grade_value)

    if grade < 7 or grade > 10:
        result.innerHTML = "Only Grades 7–10 students are eligible."
        return

    if section == "Topaz":
        team = "Blue Bears"
    elif section == "Emerald":
        team = "Green Hornets"
    elif section == "Ruby":
        team = "Red Bulldogs"
    elif section == "Sapphire":
        team = "Yellow Tigers"
    else:
        team = "Unassigned"

    result.innerHTML = (
        "Congratulations! You are eligible for the Intramurals!<br>"
    )
