from pyscript import display, document

def intrams_checker(e):
    document.getElementById('output').innerHTML = ''
    document.getElementById('image').innerHTML = ''
    
    reg_element = document.querySelector('input[name="registration"]:checked')
    clear_element = document.querySelector('input[name="clearance"]:checked')
    
    if not reg_element or not clear_element:
        display("⚠️ Please complete the checklist first!", target='output')
        return

    registration = reg_element.value
    clearance = clear_element.value
    grade = int(document.getElementById('level').value)
    section = document.getElementById('section').value

    if registration != 'registered':
        display('❌ Not eligible: Student is not registered for Intrams.', target='output')
    elif clearance != 'cleared':
        display('❌ Not eligible: Medical clearance required.', target='output')
    else:
        team_name = ""
        quote = ""
        color = ""

        # Team Assignment 
        if section == 'ruby':
            if grade in [7, 10]:
                team_name = "yellow tigers"
                quote = "“ROAR LOUDER: The Hunt Begins Here!”"
                color = "#ffcc00"
            elif grade in [8, 9]:
                team_name = "blue bears"
                quote = "“BLUE AS THE SKY, FIERCE AS THE BEAR”"
                color = "#0066ff"

        elif section == 'emerald':
            if grade in [7, 10]:
                team_name = "green hornets"
                quote = "“STING LIKE A KING: Precision in Every Move!”"
                color = "#00ff00"
            elif grade in [8, 9]:
                team_name = "red bulldogs"
                quote = "“WHO LET THE DOGS OUT”"
                color = "#ff0000"

        # Final 
        result_html = f"""
            <div style="color: {color}; text-shadow: 0 0 15px {color}aa; font-family: 'Arial Black';">
                <h3 class="mb-0">CONGRATULATIONS!</h3>
                <h1 style="font-size: 2.5rem; text-transform: uppercase;">{team_name}</h1>
                <p style="font-style: italic; color: #fff; margin-top: 10px;">{quote}</p>
            </div>
        """
        
        document.getElementById('output').innerHTML = result_html
        
        # Team Icon
        img_tag = f'<img src="{team_name}.jpg" class="img-fluid mt-3" style="max-height: 230px; border: 5px solid {color}; border-radius: 20px; box-shadow: 0 0 25px {color}55;">'
        document.getElementById("image").innerHTML = img_tag