import streamlit as st
import mysql.connector
import pandas as pd
from datetime import datetime
from streamlit_option_menu import option_menu
import bcrypt
import base64
#import request
import pdfkit  # To generate invoice PDFs
import base64
import os
from reportlab.pdfgen import canvas


#print(#FBE5C4)
st.set_page_config(page_title="CourseFlow", page_icon="📖", layout="wide")
with st.sidebar:
    choice=option_menu("MENU",options=["Home", "Authentication","Course Management", "Free course","Paid course","Quizzes & Assignments"],styles={
            #"container": {"padding": "5px", "background-color": "#0d0d0d"},
            #"icon": {"color": "#f5c518", "font-size": "20px"},
            #"nav-link": {"font-size": "18px", "margin": "5px 0px", "color": "red"},
            "nav-link-selected": {"background-color": "#3C76F3", "color": "black", "border-radius": "10px"},
            }
            )
text_colors = {
    "Home 🎥": "#f5c518",       
    "About ℹ️": "#2196F3",      
    "Login 🔓": "#FF5733",      
    "Create Account 📝": "#A569BD",  
    "Contact Us 🔑": "#4CAF50"  
}
if choice=="Home":
    
   col3,col4 = st.columns([1,3])
   with col3:
    img=st.image("download-modified.png",use_container_width=False,width=300,)
    
   with col4:
    st.write("\n")
    st.write("\n")
    st.write("\n")
    st.write("\n")
    st.markdown("""
    <h1 style='text-align: left; font-size: 100px; color: black; 
               font-family: "Courier New", monospace; font-weight: bold;
               '>
        CourseFlow
    </h1>
""", unsafe_allow_html=True)
    
    st.title("\n")
    #st.title("\n")
   st.title("Welcome to CourseFlow")
   
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'>
       E-learning has revolutionized education by making learning accessible, flexible, and engaging. 
       With the rise of digital education, platforms that offer online courses, video lectures, interactive quizzes, 
       and student progress tracking have become essential.This project aims to build a dynamic e-learning platform 
       using Streamlit, providing users with a seamless experience for accessing educational content. The platform 
       will allow students to enroll in courses, watch video lectures, take quizzes, track progress, and interact 
       with instructors, while educators can upload and manage course materials.\nThe system will be powered by Streamlit 
       for the frontend, MySQL (XAMPP) for database management, and Firebase/Auth0 for user authentication. Additionally, 
       it will feature payment integration for premium courses, a discussion forum for student engagement, and automated 
       certificate generation for course completion.\nThis project aims to create a simple yet powerful e-learning solution 
       that provides a smooth and interactive learning experience for students and educators alike. 
    </p>
 """, unsafe_allow_html=True)
   st.title("Authentication in CourseFlow Platform")
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'>
       Authentication is a crucial component of an e-learning platform as it ensures 
       secure access to courses and user data. It verifies user identity, allowing students, 
       instructors, and administrators to access appropriate content and features.
       In this project, authentication will be implemented using Firebase/Auth0 or a MySQL-based login system. Users will be 
       required to sign up and log in before accessing the platform. The system will include:
    </p>
 """, unsafe_allow_html=True)
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'>✅ User Registration & Login – Students and instructors can create accounts securely </p>""",unsafe_allow_html=True)
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'>✅ Password Hashing & Security – Storing encrypted passwords to prevent unauthorized access </p>""",unsafe_allow_html=True)
   st.title("Course Management in CourseFlow Platform")
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'>Course management is a key feature of any e-learning platform, allowing instructors to create, organize, and deliver educational content while enabling students to access and track their learning progress.
     In this project, the course management system will include:</p>""",unsafe_allow_html=True)
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'> ✅ Course Creation & Upload – Instructors can add courses with titles, descriptions, video lectures,</p>""",unsafe_allow_html=True)
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'> ✅ Course Categorization – Courses can be grouped into categories (e.g., Programming, Marketing, Science).</p>""",unsafe_allow_html=True)
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'>✅ Enrollments & Access Control – Users must enroll in courses before accessing content </p>""",unsafe_allow_html=True)
   st.title("Assignments in CouseFlow Platform")
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'>Quizzes and assignments are essential for evaluating students’ 
    understanding and reinforcing learning in an e-learning platform. They help instructors assess knowledge retention while allowing students to test their skills and track progress. </p>""",unsafe_allow_html=True)
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'> ✅ Quiz Creation – Instructors can create multiple-choice, true/false, and short-answer questions for each course.</p>""",unsafe_allow_html=True)
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'> ✅ Assignments Submission – Students can submit assignments in text format or file uploads (PDF, DOCX, images, etc.).</p>""",unsafe_allow_html=True)
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'> ✅ Progress Tracking – Quiz and assignment scores contribute to the student’s overall course completion percentage</p>""",unsafe_allow_html=True)
   st.title("Paid Courses in CourseFlow Platform")
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'> Paid courses allow instructors to monetize their content while providing students with high-quality, exclusive learning materials. Integrating a paid course system ensures that only enrolled users 
    who have completed the payment process can access premium content.</p>""",unsafe_allow_html=True)
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'>✅ Course Pricing & Subscription Models – One-time payment or subscription-based access to premium courses. </p>""",unsafe_allow_html=True)
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'> ✅ Payment Gateway Integration – Secure online payments using Razorpay, Stripe, or PayPal.</p>""",unsafe_allow_html=True)
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'>✅ Access Control – Only paid users can watch video lectures, download materials, and attempt quizzes. </p>""",unsafe_allow_html=True)
   st.markdown("""
    <p style='text-align: justify; font-size:22px; line-height:1.6; color:#444;'>✅ Invoice Generation – After successful payment, users receive an email confirmation & invoice. </p>""",unsafe_allow_html=True)
   
   #authentication part
elif choice=="Authentication":
# Database Connection & Auto-Create Tables
  def get_db_connection():
    conn = mysql.connector.connect(
        host="localhost",
        user="root",
        password="", 
        database="elearning_db"
    )
    return conn

  def create_database():
    conn = mysql.connector.connect(host="localhost", user="root", password="")
    cursor = conn.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS elearning_db")
    conn.close()

  def create_table():
    conn = get_db_connection()
    cursor = conn.cursor()
    cursor.execute("""
        CREATE TABLE IF NOT EXISTS users (
            id INT AUTO_INCREMENT PRIMARY KEY,
            username VARCHAR(255) UNIQUE NOT NULL,
            email VARCHAR(255) UNIQUE NOT NULL,
            password_hash VARCHAR(255) NOT NULL,
            role ENUM('student', 'instructor', 'admin') DEFAULT 'student'
        )
    """)
    conn.commit()
    conn.close()


  def hash_password(password):
    return bcrypt.hashpw(password.encode(), bcrypt.gensalt()).decode()

  def verify_password(password, hashed_password):
    return bcrypt.checkpw(password.encode(), hashed_password.encode())

# User Registration
  def register_user(username, email, password, role):
    conn = get_db_connection()
    cursor = conn.cursor()
    hashed_pw = hash_password(password)

    try:
        cursor.execute("INSERT INTO users (username, email, password_hash, role) VALUES (%s, %s, %s, %s)", 
                       (username, email, hashed_pw, role))
        conn.commit()
        return True
    except mysql.connector.Error:
        return False
    finally:
        conn.close()

# User Authentication
  def authenticate_user(email, password):
    conn = get_db_connection()
    cursor = conn.cursor(dictionary=True)
    cursor.execute("SELECT * FROM users WHERE email = %s", (email,))
    user = cursor.fetchone()
    conn.close()
    
    if user and verify_password(password, user['password_hash']):
        return user  # Returns user details
    return None


  create_database()
  create_table()

# Streamlit UI Styling
  st.markdown("""
    <style>
        div.stButton > button {
            width: 100% !important; /* Full Width */
            height: 60px !important; /* Increase Height */
            font-size: 20px !important; /* Bigger Text */
            font-weight: bold !important; /* Bold Text */
            border-radius: 10px !important; /* Rounded Corners */
        }
    </style>
""", unsafe_allow_html=True)

# Page Title
  st.title("📚 Authentication Platform")

# Two Columns for Register & Login Buttons
  col1, col2 = st.columns(2)

# Define Navigation Variable
  if "page" not in st.session_state:
    st.session_state["page"] = "Register"

# Buttons for Switching Pages
  with col1:
     if st.button("📝 Register", key="register_btn"):
        st.session_state["page"] = "Register"

  with col2:
     if st.button("🔑 Login", key="login_btn"):
        st.session_state["page"] = "Login"

# Registration Page
  if st.session_state["page"] == "Register":
    st.subheader("🔐 Create an Account")
    username = st.text_input("👤 Username")
    email = st.text_input("📧 Email")
    password = st.text_input("🔒 Password", type="password")

    if st.button("✅ Register Now"):
        st.success(f"🎉 Registration successful! Welcome, {username}!")

# Login Page
  elif st.session_state["page"] == "Login":
    st.subheader("🔑 Login to Your Account")
    email = st.text_input("📧 Email")
    password = st.text_input("🔒 Password", type="password")

    if st.button("🚀 Login Now"):
         st.success(f"✅ Welcome back, {email}!")
         
         
  
elif choice=="Course Management": 
  
    
  



# Initialize session state if not already done
 if 'courses' not in st.session_state:
    st.session_state.courses = []  

# Main Navigation Buttons
 if 'courses' not in st.session_state:
    st.session_state.courses = []

 st.title("📚 Course Management System")
 col1, col2 = st.columns(2)

 with col1:
    if st.button("Add Course", use_container_width=True):
        st.session_state.menu = "Add Course"
 with col2:
    if st.button("View Courses", use_container_width=True):
        st.session_state.menu = "View Courses"

# Default to View Courses if no menu selected
 if 'menu' not in st.session_state:
    st.session_state.menu = "View Courses"

 menu = st.session_state.menu

# Instructor - Add Course
 if menu == "Add Course":
    st.header("📚 Add a New Course")
    title = st.text_input("📌 Course Title")
    description = st.text_area("📝 Course Description")
    category = st.selectbox("📂 Category", ["Programming", "Business", "Health", "Design"])
    level = st.selectbox("📈 Difficulty Level", ["Beginner", "Intermediate", "Advanced"])
    video_link = st.text_input("▶️ YouTube Video Link")
    pdf_file = st.file_uploader("📄 Upload Course Material (PDF)", type=["pdf"])
    course_type = st.radio("💰 Course Type", ["Free", "Paid"])  # New option for course type
    
    if st.button("✅ Add Course"):
        if title and description and category and level:
            pdf_data = pdf_file.read() if pdf_file else None
            course_id = len(st.session_state.courses) + 1
            st.session_state.courses.append({
                "id": course_id,
                "title": title,
                "description": description,
                "category": category,
                "level": level,
                "video_link": video_link,
                "pdf_material": pdf_data,
                "course_type": course_type  # Add course type to the course details
            })
            st.success("🎉 Course added successfully!")
            st.rerun()
        else:
            st.error("⚠️ Please fill in all fields.")

# View Courses
 elif menu == "View Courses":
    st.header("📋 Available Courses")
    if not st.session_state.courses:
        st.info("No courses available.")
    else:
        for course in st.session_state.courses:
            st.subheader(f"📖 {course['id']}: {course['title']}")
            st.write(f"📝 {course['description']}")
            st.write(f"📂 Category: {course['category']} | 📈 Level: {course['level']}")
            st.write(f"💰 Course Type: {course['course_type']}")  # Display course type
            if course["video_link"]:
                st.video(course["video_link"])  # Show video directly
            if course["pdf_material"]:
                b64 = base64.b64encode(course["pdf_material"]).decode()
                href = f'<a href="data:application/pdf;base64,{b64}" download="course_material.pdf">📄 Download Course Material</a>'
                st.markdown(href, unsafe_allow_html=True)
elif choice=="Free course":
  st.title("Free Course Platform")
  select=option_menu(menu_title="Free courses",options=["Python","C programming","Machine Learning","java","Blender"],default_index=0,orientation="horizontal")
  if select=="Python":
    st.header("Python course playlist")
    
    cols1 = st.columns(4)
    cols1[0].video("https://youtu.be/XIR20HH8mNY?si=YpgwvVK8WzFTSmzG")
    cols1[0].subheader("Lec-1: What is Python? Introduction to Python 🐍")
    cols1[1].video("https://youtu.be/SowuwSv7304?si=G0NoHYMBTpTtEp-m")
    cols1[1].subheader("Lec-2: ‘Hello World’ in Python 🐍 vs Others ")
    cols1[2].video("https://youtu.be/ahEzdQe45Bk?si=BHh_d61Odrit7CFK")
    cols1[2].subheader("Lec-3: Variables in Python 🐍 with Execution")
    cols1[3].video("https://youtu.be/k7OTRmVrw7w?si=CiWtlIh2CDW3B1Mu")
    cols1[3].subheader("Lec-4: Data Types in Python 🐍")
    #cols1[4].video("https://youtu.be/XFRyVsSdT28?si=uR-oUwlC7Y7wt2aH")
    #cols1[4].subheader("Lec-5: Input from User in Python 🐍")
    
    cols2 = st.columns(4)
    cols2[0].video("https://youtu.be/XFRyVsSdT28?si=uR-oUwlC7Y7wt2aH")
    cols2[0].subheader("Lec-5: Input from User in Python 🐍")
    cols2[1].video("https://youtu.be/c98KSQXQopI?si=pPvcsBirlrLXr4Ph")
    cols2[1].subheader("Lec-6: Typecasting in Python 🐍 with Execution")
    cols2[2].video("https://youtu.be/WggPY2Y2Qx0?si=OkLTnXUmMOtB8rLh")
    cols2[2].subheader("Lec-7: Escape Character in Python 🐍 with Execution 💻🖥️")
    cols2[3].video("https://youtu.be/3HKdkws6YxQ?si=dBn-wzp2DoKrXAbj")
    cols2[3].subheader("Lec-8: Operators in Python 🐍 Precedence & Associativity")
    
    cols3 = st.columns(4)
    cols3[0].video("https://youtu.be/LEhXy-oBn6U?si=VUi8pSR84cXZcSHT")
    cols3[0].subheader("Lec-9: Python Arithmetic Operators Explained")
    cols3[1].video("https://youtu.be/M-JKYzxgHCo?si=vM7XvDRQ1FQ3Aa6K")
    cols3[1].subheader("Lec-10: Logical operators in Python")
    
    st.header("Full playlist on my paid course......")
  
  elif select=="C programming":
    st.header("C programming course playlist")
    
    cols1 = st.columns(4)
    cols1[0].video("https://youtu.be/EjavYOFoJJ0?si=5pApfbuVrcksEiiW")
    cols1[0].subheader("C_01 Introduction to C Language")
    cols1[1].video("https://youtu.be/E6jtj-7xJoA?si=cfQU9Iv0GMBKwbHx")
    cols1[1].subheader("C_02 Low level vs High level Languages ")
    cols1[2].video("https://youtu.be/qcEBXrqFLe8?si=eIXuj95stBZWxrvu")
    cols1[2].subheader("C_03 Language Translators | Compiler | Interpreter ")
    cols1[3].video("https://youtu.be/i3SWaOhjPCY?si=17t2HGx8Y3IuGJvG")
    cols1[3].subheader("C_04 Features of C Language | Use of C Language")
    
    cols2 = st.columns(4)
    cols2[0].video("https://youtu.be/HucJhUkDJuk?si=gKtacnl6Z_DTFZcC")
    cols2[0].subheader("C_05 Structure of a C Program")
    cols2[1].video("https://youtu.be/_FOkG5D4NBo?si=tO1JPoVvbLQs9BCO")
    cols2[1].subheader("C_06 Execution Process of a C Program")
    cols2[2].video("https://youtu.be/6gVT64lk764?si=rbkbaPAWM9115ptk")
    cols2[2].subheader("C_07 Constants in C | Types of Constants")
    cols2[3].video("https://youtu.be/dhh5lrXXXYw?si=oWKOtApaJIUR4ds6")
    cols2[3].subheader("C_08 Variables in C Programming")
    
    cols3 = st.columns(4)
    cols3[0].video("https://youtu.be/Ywnv78X7TAg?si=hEcXu49Bo5zVsJmM")
    cols3[0].subheader("C_09 Keywords and Identifiers")
    cols3[1].video("https://youtu.be/NyT9vvSBoeo?si=r28YnLZcEaP_Gm2C")
    cols3[1].subheader("C_10 Data Types in C")
    
    st.header("Full playlist on my paid course......")
    
  elif select=="Machine Learning":
     st.header("Machine Learning course playlist")
    
     cols1 = st.columns(4)
     cols1[0].video("https://youtu.be/Y4qO9unerGs?si=8fDlUNQoNDqc6JJm")
     cols1[0].subheader("1.Introduction To Machine Learning")
     cols1[1].video("https://youtu.be/YHcAQKrh3E4?si=M77hUcCard0i166r")
     cols1[1].subheader("2.Classic Machine And Adaptive Machine")
     cols1[2].video("https://youtu.be/1f61P_TQvbk?si=WhFCMsUUlDp9A8Gj")
     cols1[2].subheader("3.Basics Of Training And Testing Phase")
     cols1[3].video("https://youtu.be/ICCA3-7a5bw?si=OhFdQav0UYEP21A9")
     cols1[3].subheader("4.Overfitting and Underfitting Explained")
     
     cols2 = st.columns(4)
     cols2[0].video("https://youtu.be/vZDDmULsCUU?si=78JImRypXwy4SQMu")
     cols2[0].subheader("5.Feature Selection Techniques Explained with Examples")
     cols2[1].video("https://youtu.be/6_YvpI-oDIs?si=pBmtN_26KO7-WnUN")
     cols2[1].subheader("6.MultiClass Classification Approaches")
     cols2[2].video("https://youtu.be/83x5X66uWK0?si=mfD8ermd19JeU9Jd")
     cols2[2].subheader("7.Basics Of Principal Component Analysiss")
     cols2[3].video("https://youtu.be/o0NNUeWNnL4?si=J3KzRCVSOK4mhVSg")
     cols2[3].subheader("8.Principal Component Analysis(PCA) Part-2")
    
     cols3 = st.columns(4)
     cols3[0].video("https://youtu.be/_ZkFfrCfIws?si=ogY8J3vEUXFyMkaO")
     cols3[0].subheader("9.Principal Component Analysis Part-3")
     cols3[1].video("https://youtu.be/nOYW31rrkig?si=XNJleFMFrKlpqxLw")
     cols3[1].subheader("Regression Analysis ")
    
     st.header("Full playlist on my paid course......")
     
  elif select=="java":
     st.header("Java course playlist")
    
     cols1 = st.columns(4)
     cols1[0].video("https://youtu.be/ntLJmHOJ0ME?si=-XBq7e2e3qb9XP8v")
     cols1[0].subheader("1.Introduction to Java + Installing Java JDK")
     cols1[1].video("https://youtu.be/zIdg7hkqNE0?si=_YWGhP24RTyxn-fT")
     cols1[1].subheader("2.Basic Structure of a Java Program")
     cols1[2].video("https://youtu.be/X0zdAG7gfgs?si=q6iqD2GVTTzAurwo")
     cols1[2].subheader("3.Java Tutorial: Variables and Data Types")
     cols1[3].video("https://youtu.be/b2VJmyarV3I?si=2TKNlfsO8iYFYSOh")
     cols1[3].subheader("4.Java Tutorial: Literals in Java")
     
     cols2 = st.columns(4)
     cols2[0].video("https://youtu.be/HRfmLqqvzUs?si=qVRVjWwKdYXliIva")
     cols2[0].subheader("5.Java Tutorial: Getting User Input in Java")
     cols2[1].video("https://youtu.be/C5me8SeuW9M?si=h61mSpETk7gdsauy")
     cols2[1].subheader("6.Java Programming Exercise 1")
     cols2[2].video("https://youtu.be/d9oF3MNzmuk?si=2KcTNzOBJ3dBdXgm")
     cols2[2].subheader("7.Java Tutorial: Chapter 1- Practice Set")
     cols2[3].video("https://youtu.be/pnn2VTSr1Ko?si=HEOP2iG-ejmcJKkP")
     cols2[3].subheader("8.Java Tutorial: Operators, Types of Operators")
    
     cols3 = st.columns(4)
     cols3[0].video("https://youtu.be/vh16INx13h4?si=PV9i84nXtoDxtCC4")
     cols3[0].subheader("9.Java Tutorial: Associativity of Operators in Java")
     cols3[1].video("https://youtu.be/xGsUs3XQ0t0?si=euNI6WzvNq3YrwDM")
     cols3[1].subheader("Java Tutorial: Data Type of Expressions & Increment/Decrement")
    
     st.header("Full playlist on my paid course......")
     
  elif select=="Blender":
     st.header("Blender course playlist")
    
     cols1 = st.columns(4)
     cols1[0].video("https://youtu.be/At9qW8ivJ4Q?si=iDDPvE-109vOsmCg")
     cols1[0].subheader("Blender Day 1 - Absolute Basics - Introduction Series for Beginners")
     cols1[1].video("https://youtu.be/cdgJaMGx6XM?si=hJHqhlfzwH7Bz__F")
     cols1[1].subheader("Blender Day 2 - Editing Objects - Introduction Series")
     cols1[2].video("https://youtu.be/NfD9Nc1KmYM?si=Elk8JRv7MnFRcGbg")
     cols1[2].subheader("Blender Day 3 - Modifiers")
     cols1[3].video("https://youtu.be/qsXlL1WXEQA?si=rvOcOMpMWZPMHA4v")
     cols1[3].subheader("Blender Day 4 - Shading/Texturing/UV")
     
     cols2 = st.columns(4)
     cols2[0].video("https://youtu.be/3QqPY78cK1k?si=VpHyEyPtYEmGIoqS")
     cols2[0].subheader("Blender Day 5 - Lighting")
     cols2[1].video("https://youtu.be/IYEaY6RTUzc?si=R36-XwAJaIPGzwkm")
     cols2[1].subheader("Blender Day 6- Modeling Aircraft")
     cols2[2].video("https://youtu.be/ZnWsCD1Ir2s?si=eAzE2q20ZDwYqtHG")
     cols2[2].subheader("Blender Day 7- Animating Aircraft")
     
     st.header("Full playlist on my paid course......")
     
     
     
elif choice=="Paid course":


# Initialize purchased courses in session state
  from reportlab.pdfgen import canvas

# Initialize purchased courses in session state
  if "purchased_courses" not in st.session_state:
    st.session_state.purchased_courses = set()

# Updated Course Data with more courses
  courses = [
    {
        "id": 1,
        "title": "Python for Beginners",
        "price": 10,
        "video": "https://www.youtube.com/watch?v=kqtD5dpn9C8",
        "image": "https://upload.wikimedia.org/wikipedia/commons/thumb/0/0a/Python.svg/1200px-Python.svg.png",
    },
    {
        "id": 2,
        "title": "Data Science Mastery",
        "price": 20,
        "video": "https://www.youtube.com/watch?v=ua-CiDNNj30",
        "image": "https://thumbs.dreamstime.com/b/data-science-logo-icon-design-vector-100675205.jpg",
    },
    {
        "id": 3,
        "title": "Web Development Bootcamp",
        "price": 15,
        "video": "https://www.youtube.com/watch?v=Q33KBiDriJY",
        "image": "https://upload.wikimedia.org/wikipedia/commons/6/61/HTML5_logo_and_wordmark.svg",
    },
    {
        "id": 4,
        "title": "Java Programming",
        "price": 12,
        "video": "https://www.youtube.com/watch?v=eIrMbAQSU34",
        "image": "https://upload.wikimedia.org/wikipedia/en/3/30/Java_programming_language_logo.svg",
    },
    {
        "id": 5,
        "title": "C Programming",
        "price": 10,
        "video": "https://www.youtube.com/watch?v=KJgsSFOSQv0",
        "image": "https://upload.wikimedia.org/wikipedia/commons/1/19/C_Logo.png",
    },
    {
        "id": 6,
        "title": "C++ Masterclass",
        "price": 14,
        "video": "https://www.youtube.com/watch?v=vLnPwxZdW4Y",
        "image": "https://upload.wikimedia.org/wikipedia/commons/1/18/ISO_C%2B%2B_Logo.svg",
    },
    {
        "id": 7,
        "title": "Blender 3D Animation",
        "price": 18,
        "video": "https://www.youtube.com/watch?v=bpvh-9H8S1g",
        "image": "https://upload.wikimedia.org/wikipedia/commons/0/0c/Blender_logo_no_text.svg",
    },
    {
        "id": 8,
        "title": "JavaScript Essentials",
        "price": 16,
        "video": "https://www.youtube.com/watch?v=W6NZfCO5SIk",
        "image": "https://upload.wikimedia.org/wikipedia/commons/6/6a/JavaScript-logo.png",
    },
]

  st.title("💰 Paid Courses Platform")
  st.header("📚 Available Courses")

  def generate_invoice(course):
    """Generate a PDF invoice for the purchased course."""
    invoice_path = f"invoice_{course['id']}.pdf"
    c = canvas.Canvas(invoice_path)
    c.drawString(100, 750, f"Invoice for {course['title']}")
    c.drawString(100, 730, f"Price: ${course['price']}")
    c.save()

    with open(invoice_path, "rb") as f:
        invoice_base64 = base64.b64encode(f.read()).decode()

    os.remove(invoice_path)  # Clean up the file after encoding
    return invoice_base64

  for course in courses:
    st.markdown("---")  # Divider for better UI
    col1, col2, col3, col4 = st.columns([1, 2, 1, 2], gap="large")

    with col1:
        # 🔥 FIX: All images now have the same size (150px)
        try:
            st.image(course["image"], width=250)
        except Exception as e:
            st.warning(f"Error loading image: {e}")

    with col2:
        st.subheader(course["title"])
        st.write(f"💲 **Price:** ${course['price']}")

    with col3:
        if course["id"] in st.session_state.purchased_courses:
            st.success("✅ Purchased")
        else:
            if st.button(f"Buy {course['title']}", key=f"buy_{course['id']}"):
                # Generate invoice and store in session state
                invoice_base64 = generate_invoice(course)
                st.session_state[f"invoice_{course['id']}"] = invoice_base64
                st.session_state.purchased_courses.add(course["id"])

                st.success("🎉 Purchase Successful! You can now access the course.")
                st.rerun()

    with col4:
        if course["id"] in st.session_state.purchased_courses:
            st.video(course["video"])
            invoice_data = st.session_state.get(f"invoice_{course['id']}")
            if invoice_data:
                st.markdown(
                    f'[📄 Download Invoice](data:application/pdf;base64,{invoice_data})',
                    unsafe_allow_html=True
                )
elif choice=="Quizzes & Assignments":
   def add_custom_css():
     custom_css = """
    <style>
        body { font-family: Arial, sans-serif; }
        h1, h2, h3 { color: #4CAF50; }
        .stButton>button { background-color: #4CAF50; color: white; font-size: 20px; padding: 12px; border-radius: 10px; }
        .stRadio>div { font-size: 18px; }
        .stFileUploader { font-size: 18px; }
        .stSelectbox>div { font-size: 18px; }
    </style>
    """
     st.markdown(custom_css, unsafe_allow_html=True)

   add_custom_css()

# Initialize session state
   if "quiz_scores" not in st.session_state:
    st.session_state.quiz_scores = {}
   if "assignments" not in st.session_state:
    st.session_state.assignments = {}
   if "user_answers" not in st.session_state:
    st.session_state.user_answers = {}

# Define quiz questions for multiple subjects
   quiz_questions = {
    "Python": [
        {"question": "What is the output of `print(2 ** 3)`?", "options": ["6", "8", "4", "16"], "answer": "8"},
        {"question": "Which keyword is used to define a function in Python?", "options": ["func", "def", "define", "function"], "answer": "def"},
        {"question": "True/False: Python is a compiled language.", "options": ["True", "False"], "answer": "False"},
        {"question": "What is the correct way to write a comment in Python?", "options": ["// comment", "# comment", "/* comment */", "-- comment"], "answer": "# comment"},
        {"question": "Which data type is immutable?", "options": ["List", "Dictionary", "Tuple", "Set"], "answer": "Tuple"},
    ],
    "Data Science": [
        {"question": "What does 'NaN' stand for?", "options": ["Not a Name", "Not a Number", "No Allocation Number", "None"], "answer": "Not a Number"},
        {"question": "Which library is commonly used for data visualization?", "options": ["NumPy", "Pandas", "Matplotlib", "TensorFlow"], "answer": "Matplotlib"},
        {"question": "Which ML algorithm is supervised learning?", "options": ["K-Means", "Linear Regression", "DBSCAN", "Apriori"], "answer": "Linear Regression"},
        {"question": "What does PCA stand for?", "options": ["Principal Component Analysis", "Predictive Computational Algorithm", "Primary Cluster Assignment", "Partial Component Adjustment"], "answer": "Principal Component Analysis"},
        {"question": "Which of these is not a Python library for ML?", "options": ["Scikit-learn", "Seaborn", "TensorFlow", "PyTorch"], "answer": "Seaborn"},
    ],
    "Java": [
        {"question": "Which keyword is used to declare a class in Java?", "options": ["class", "Class", "define", "struct"], "answer": "class"},
        {"question": "Which method is the entry point of a Java program?", "options": ["start()", "run()", "main()", "execute()"], "answer": "main()"},
        {"question": "What is Java's default package?", "options": ["util", "lang", "main", "java"], "answer": "lang"},
        {"question": "Which of these is not a Java data type?", "options": ["int", "float", "char", "real"], "answer": "real"},
        {"question": "Which keyword is used for inheritance?", "options": ["this", "extends", "super", "implements"], "answer": "extends"},
    ],
    "C++": [
        {"question": "Which operator is used for pointers?", "options": ["*", "&", "#", "$"], "answer": "*"},
        {"question": "Which of these is a valid data type in C++?", "options": ["integer", "double", "number", "real"], "answer": "double"},
        {"question": "Which function is used to take input?", "options": ["print()", "scanf()", "cin>>", "input()"], "answer": "cin>>"},
        {"question": "What is used to terminate a statement?", "options": [".", ":", ";", ","], "answer": ";"},
        {"question": "Which loop runs at least once?", "options": ["for", "while", "do-while", "none"], "answer": "do-while"},
    ],
    "Web Development": [
        {"question": "Which language is used for styling webpages?", "options": ["HTML", "CSS", "JavaScript", "PHP"], "answer": "CSS"},
        {"question": "Which tag is used for hyperlinks?", "options": ["<link>", "<a>", "<href>", "<h>"], "answer": "<a>"},
        {"question": "What does HTML stand for?", "options": ["HyperText Markup Language", "Hyper Transfer Markup Language", "HyperTool Machine Language", "None"], "answer": "HyperText Markup Language"},
        {"question": "Which property changes text color?", "options": ["font-color", "text-style", "color", "background"], "answer": "color"},
        {"question": "Which of these is a JavaScript library?", "options": ["React", "CSS", "Bootstrap", "JQuery"], "answer": "React"},
    ],
    "AI & ML": [
        {"question": "What does AI stand for?", "options": ["Artificial Intelligence", "Automated Interface", "Advanced Input", "Algorithmic Integration"], "answer": "Artificial Intelligence"},
        {"question": "Which algorithm is used for classification?", "options": ["Linear Regression", "Decision Tree", "K-Means", "DBSCAN"], "answer": "Decision Tree"},
        {"question": "What is overfitting?", "options": ["Model fits too well", "Model is too simple", "Model runs too fast", "None"], "answer": "Model fits too well"},
        {"question": "What is a neural network?", "options": ["Graph", "Algorithm", "Biological system", "Function"], "answer": "Algorithm"},
        {"question": "Which framework is used for deep learning?", "options": ["Django", "TensorFlow", "Flask", "jQuery"], "answer": "TensorFlow"},
    ],
}

# UI Design
   st.title("📝 Quizzes & Assignments")
   st.markdown("---")

# Select Subject
   subject = st.selectbox("📚 Select a Subject", list(quiz_questions.keys()))

# Quiz Section
   st.header(f"📖 {subject} Quiz")
   score = 0
   total_questions = len(quiz_questions[subject])

   for i, q in enumerate(quiz_questions[subject]):
     st.subheader(f"Q{i+1}: {q['question']}")
     user_answer = st.radio("Choose your answer:", q["options"], key=f"q_{subject}_{i}")
     st.session_state.user_answers[f"{subject}_{i}"] = user_answer

# Finish Quiz Button
   if st.button("✅ Finish Quiz"):
    correct_answers = 0
    for i, q in enumerate(quiz_questions[subject]):
        if st.session_state.user_answers.get(f"{subject}_{i}") == q["answer"]:
            correct_answers += 1
            st.success(f"Q{i+1}: ✅ Correct")
        else:
            st.error(f"Q{i+1}: ❌ Incorrect (Correct answer: {q['answer']})")
    
    st.session_state.quiz_scores[subject] = (correct_answers / total_questions) * 100
    st.success(f"🎉 You scored {correct_answers}/{total_questions} ({st.session_state.quiz_scores[subject]:.2f}%)")

# Assignment Section
   st.header("📂 Assignment Submission")
   uploaded_file = st.file_uploader("📎 Upload assignment (PDF only)", type=["pdf"])

   if uploaded_file:
    file_path = os.path.join("assignments", uploaded_file.name)
    with open(file_path, "wb") as f:
        f.write(uploaded_file.getbuffer())
    st.session_state.assignments[subject] = file_path
    st.success(f"📂 Assignment submitted successfully: {uploaded_file.name}")
   else:
    st.error("❌ Only PDF files are allowed for submission.")

# Progress Tracking
   st.header("📊 Progress Tracking")
   if subject in st.session_state.quiz_scores:
    st.write(f"📌 **Quiz Score:** {st.session_state.quiz_scores[subject]:.2f}%")
   else:
    st.write("❌ No quiz score recorded yet.")

   if subject in st.session_state.assignments:
    st.write(f"✅ **Assignment Submitted:** {st.session_state.assignments[subject]}")
   else:
    st.write("❌ No assignment submitted yet.")
