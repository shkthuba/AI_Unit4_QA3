import re

def get_response(user_input: str) -> str:
    text = user_input.lower().strip()

    # Exit
    if text in ["bye", "exit", "quit", "goodbye"]:
        return "Thank you for contacting the college helpdesk. Goodbye!"

    # Greetings
    if re.search(r"\b(hi|hello|hey|good morning|good evening)\b", text):
        return "Hello! How can I help you with college-related information?"

    # Courses offered
    if re.search(r"\b(course|courses|programs|degree)\b", text):
        return (
            "We offer B.Tech, B.Sc, B.Com, B.A, MBA, and MCA programs."
        )

    # Admission details
    if re.search(r"\b(admission|apply|application)\b", text):
        return (
            "Admissions are based on entrance exams and merit.\n"
            "You can apply online through our official website."
        )

    # Fee structure
    if re.search(r"\b(fees|fee structure|cost)\b", text):
        return (
            "Fee structure depends on the course.\n"
            "Please visit the college website or contact the accounts office."
        )

    # Exams
    if re.search(r"\b(exam|exams|semester)\b", text):
        return (
            "Semester exams are conducted twice a year.\n"
            "Exam schedules are shared on the notice board and website."
        )

    # College timings
    if re.search(r"\b(timings|college hours|open)\b", text):
        return (
            "College timings are from 9:00 AM to 4:00 PM (Mon–Fri)."
        )

    # Hostel facility
    if re.search(r"\b(hostel|accommodation)\b", text):
        return (
            "Hostel facilities are available for boys and girls.\n"
            "Rooms are allotted on a first-come, first-served basis."
        )

    # Contact information
    if re.search(r"\b(contact|phone|email)\b", text):
        return (
            "You can contact us at:\n"
            "Phone: 9876543210\n"
            "Email: info@college.edu"
        )

    # Default reply
    return (
        "Sorry, I didn't understand that.\n"
        "You can ask about courses, admissions, fees, exams, hostel, "
        "college timings or contact details."
    )

def college_chatbot():
    print("CollegeBot: Welcome! I am your college information assistant.")
    print("Type 'bye' to exit.\n")

    while True:
        user_input = input("You: ")
        response = get_response(user_input)
        print("CollegeBot:", response)

        if user_input.lower() in ["bye", "exit", "quit"]:
            break

# Run chatbot
college_chatbot()
