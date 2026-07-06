import streamlit as st

from auth import Auth
from student import Student
from questions import Question
from test import Test
from result import Result
from question_utils import get_question_value

st.set_page_config(
    page_title="Online Exam System",
    page_icon="📝",
    layout="wide",
    )

# session

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False
    
if "user" not in st.session_state:
    st.session_state.user = None
    
if "page" not in st.session_state:
    st.session_state.page ="Login" 


def logout():
    st.session_state.logged_in = False
    st.session_state.user = None
    st.session_state.page = "Login"
    
    st.rerun()
    
# Login / Register

if not st.session_state.logged_in:
    st.title(" Online Exam System")
    
    option = st.sidebar.radio(
        "Menu",
        ["Login",
        "Register"]
    )
    
    # Login Screen
    
    if option == "Login":
        
        st.subheader("Student / Admin Login")
        email = st.text_input("Email")
        
        password = st.text_input(
            "Password",
            type="password"
        )
        
        if st.button("Login"):
            
            user = Auth.login(
                email,
                password
            )
            
            if user:
                st.session_state.logged_in = True
                st.session_state.user = user
                st.success(
                    
                    f"Welcome {user['name']}"
                    
                )
               # st.rerun()
                
            else:
                
                st.error(
                    "Invalid email or password"
                )
                
    #Register
    
    else:
        st.subheader("Student Registration")
        
        student_id = st.number_input(
            "Student_ID",
            min_value=1
        )
        
        name = st.text_input("Name")
        email = st.text_input("Email")
        password = st.text_input(
            "Password",
            type="password"
        )
        
        if st.button("Register"):
            
            success , message = Student.register(
                
                student_id,
                name,
                email,
                password
            )
            
            if success:
                st.success(message)
                
            else:
                st.error(message)
    #important to stop the execution of the code after login/register            
    st.stop()            
                
# After Login

user = st.session_state.user
if user is None:
    st.error("Please login first")
    st.stop()
    st.sidebar.success(
         f"Hello {user['name']}"
    ) 
st.sidebar.write(
         "Role :", user["role"]
    ) 
if st.sidebar.button("Logout"):
         logout()

# Routing

if user["role"] == "admin":
    menu = st.sidebar.selectbox(
        "Admin Menu",
        [
            "Dashboard",
            "Add Question",
            "View Question",
            "Create Test",
            "View Test",
            "View Results"
        ]
    ) 
else:
    menu = st.sidebar.selectbox(
        "Student Menu",
        [
             "Dashboard",
             "Available Tests",
             "My Results"
        ]
   )

    #Dashboard
if menu == "Dashboard":
  st.title("Dashboard")
  st.success(f"Welcome to the Dashboard, {user['name']}")
  st.write("Role :", user["role"])

  questions = Question.get_all_questions()
  Students = Student.get_all_students()
  tests = Test.get_all_tests()
  results = Result.get_all_results() 


  c1 , c2 = st.columns(2)

  with c1:
      st.metric(
           "Total Questions",
           len(questions)
       )
      st.metric(
               "total Students",
               len(Students)
        )
        
      with c2:
        st.metric(
            "Total Tests",
           len(tests)
        )
        st.metric(
            "results Published",
            len(results)
        )
      
elif menu == "Add Question":      
    st.title("Add Question")
    with st.form("question_form"):
        question_id = st.number_input(
            "Question ID",
            min_value=1,
            step=1
        )
        
        question = st.text_area("Question")
        option_a = st.text_input("Option A")
        option_b = st.text_input("Option B")
        option_c = st.text_input("Option C")
        option_d = st.text_input("Option D")

        correct_answer = st.selectbox(
            "Correct Answer",
            [
                option_a,
                option_b,
                option_c,
                option_d
            ]
        )

        marks = st.number_input(
            "Marks",
            min_value=1,
            value=1
        )

        submit = st.form_submit_button(
            "save question"
        )

        if submit:
            success , message = Question.add_question(
                question_id,
                question,
                option_a,
                option_b,
                option_c,
                option_d,
                correct_answer,
                marks
            )
            
            if success:
                st.success(message)
            else:
                st.error(message)

elif menu == "View Question":
    st.title("View Questions")   

    Questions = Question.get_all_questions()         
    if len(Questions) == 0:
        st.warning("No questions found")

    else:
        for q in Questions:
            with st.expander(f"Question ID : {get_question_value(q, 'question_id', 'N/A')}"):
                st.write(f"** Question : ** {get_question_value(q, 'question', 'No question text')}")

                st.write(f"option A : {get_question_value(q, 'option_a', 'N/A')}")
                st.write(f"option B : {get_question_value(q, 'option_b', 'N/A')}")
                st.write(f"option C : {get_question_value(q, 'option_c', 'N/A')}")
                st.write(f"option D : {get_question_value(q, 'option_d', 'N/A')}")
                st.success(f"Correct Answer : {get_question_value(q, 'correct_answer', 'N/A')}")
                st.write(f"Marks : {get_question_value(q, 'marks', 0)}")
    
    st.divider()
    st.subheader("Delete Question")

    delete_id = st.number_input(
        "Enter Question ID to delete",
        
        step=1,
        key="delete_question"
    )

    if st.button("Delete Question"):

        result = Question.delete_question(delete_id)
        if result:
            st.success("Question deleted successfully")

            st.rerun()
        else:
            st.error("Failed to delete question")


# Create Test

elif menu == "Create Test":

    st.title("Create Test")

    questions = Question.get_all_questions()
    if len(questions) == 0:
        st.warning("Plz Add Questions First")
    else:
        with st.form("create_test_form"):
            test_id = st.number_input(
                "Test ID",
                min_value=1,
                step=1
            )
            title = st.text_input("Test Title")
            durattion = st.number_input(
                "Test Duration (in minutes)",
                min_value=1,
                value=30
            )

            question_options = {}

            for q in questions:
                question_options[
                    f"{q['question_id']}-{q['question']}"
                ] = q["question_id"]

            selected_questions = st.multiselect(
                "Select Questions",
                options=list(question_options.keys()),
                key="selected_test_questions"
            )

            submit = st.form_submit_button("Create Test")
            if submit:
                if len(selected_questions) == 0:
                    st.error("Plz select at least one question")
                else:
                    question_ids = []
                    for item in selected_questions:
                        question_ids.append(
                            question_options[item]
                        )
                    success , message = Test.create_test(
                        test_id,
                        title,
                        durattion,
                        question_ids
                    )

                    if success:
                        st.success(message)
                    else:
                        st.error(message)   

# view Test

elif menu == "View Test":

    st.title("View Tests")

    tests = Test.get_all_tests()

    if len(tests) == 0:
        st.warning("No Tests Available")

    else:
        for test in tests:

            with st.expander(f"Test ID : {test['test_id']}"):

                st.write("### Test Details")

                st.write(f"Title : {test['title']}")
                st.write(f"Duration : {test['duration']} Minutes")

                st.write("Questions Included")

                for qid in test["questions"]:
                    st.write(f"Question ID : {qid}")

        st.divider()

        st.subheader("Delete Test")

        delete_id = st.number_input(
            "Enter Test ID",
            min_value=1,
            step=1,
            key="delete_test"
        )

        if st.button("Delete Test"):

            result = Test.delete_test(delete_id)

            if result:
                st.success("Test Deleted Successfully")
                st.rerun()

            else:
                st.error("Unable to Delete Test")


# results
elif menu == "View Results":

    st.title("All Results")

    results = Result.get_all_results()

    if len(results) == 0:

        st.warning("No Results Found")

    else:

        for r in results:

            with st.expander(

                f"Student {r['student_id']} - Test {r['test_id']}"

            ):

                st.write(f"Student ID : {r['student_id']}")

                st.write(f"Test ID : {r['test_id']}")

                st.write(f"Score : {r['score']}")

                st.write(f"Total Marks : {r['total_marks']}")

                percentage = (r["score"]/r["total_marks"])*100

                st.write(f"Percentage : {percentage:.2f}%")



                                 

