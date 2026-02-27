# import streamlit as st

# st.set_page_config(page_title="Data Scientist Portfolio", page_icon="📊", layout="wide")

# # Sidebar
# st.sidebar.title("📌 Navigation")
# page = st.sidebar.radio("Go to", ["Home", "About", "Skills", "Projects", "Resume", "Contact"])

# # HOME
# if page == "Home":
#     st.title("👋 Hi, I'm Prakash")
#     st.subheader("Aspiring Data Scientist")
#     st.write("""
#     I am passionate about Data Science and Machine Learning. 
#     I build data-driven solutions and deploy them using Streamlit.
#     """)
#     st.image("https://cdn-icons-png.flaticon.com/512/1995/1995574.png", width=200)

# # ABOUT
# elif page == "About":
#     st.title("👨‍💻 About Me")
#     st.write("""
#     I am an aspiring Data Scientist with hands-on experience in data preprocessing,
#     exploratory data analysis, feature engineering, and machine learning model building.
#     I enjoy solving real-world problems using data.
#     """)

# # SKILLS
# elif page == "Skills":
#     st.title("🧠 Skills")
#     st.write("### Programming")
#     st.write("- Python")
#     st.write("### Data & Analysis")
#     st.write("- Pandas, NumPy, SQL")
#     st.write("### Visualization")
#     st.write("- Power BI, Matplotlib, Seaborn")
#     st.write("### Machine Learning")
#     st.write("- Scikit-learn, TensorFlow")
#     st.write("### Tools")
#     st.write("- Streamlit, GitHub, MySQL")

# # PROJECTS
# elif page == "Projects":
#     st.title("📊 Projects")

#     st.subheader("IMDb Movie Analysis")
#     st.write("Tech: Python, SQL, Selenium, Streamlit")
#     st.write("Scraped IMDb data and built an interactive dashboard.")

#     st.subheader("Stock Market Performance Analysis")
#     st.write("Tech: Python, Pandas, Power BI, SQL")
#     st.write("Analyzed Nifty 50 stock trends and visualized sector-wise insights.")

#     st.subheader("Swiggy Recommendation System")
#     st.write("Tech: Python, Machine Learning, Streamlit")
#     st.write("Built a restaurant recommendation system using clustering techniques.")

 

#     st.subheader("Fish Image Classification")
#     st.write("Tech: Deep Learning, CNN, TensorFlow")
#     st.write("Built a CNN model to classify multiple fish species.")

# # RESUME
# elif page == "Resume":
#     st.title("📄 Resume")

#     st.subheader("Prakash M")
#     st.write("**Python & Generative AI Developer (Fresher)**")
#     st.write("📧 prakashmanisathiya@gmail.com | 📞 9025578339")
#     st.write("📍 Chennai, Tamil Nadu | Willing to Relocate to Pune")

#     st.write("---")

#     st.subheader("Professional Summary")
#     st.write("""
#     Entry-level Python & Generative AI Developer with a strong foundation in Python programming, 
#     data structures, and machine learning concepts. Proficient in NumPy, Pandas, and Scikit-learn 
#     with hands-on experience in building and evaluating ML models. Familiar with Generative AI 
#     concepts such as LLMs, embeddings, transformers, and prompt engineering. Skilled in working 
#     with APIs and JSON for backend AI applications. Eager to contribute to AI-driven solutions.
#     """)

#     st.subheader("Skills")
#     st.write("Python, SQL, NumPy, Pandas, Scikit-learn, Machine Learning, Generative AI, Git")

#     st.subheader("Projects")
#     st.write("""
#     🔹 **CNC Milling Fault Detection (ANN Model)**  
#     Built ANN model for fault detection with 92% accuracy using sensor datasets.

#     🔹 **Fish Image Classification (CNN & Transfer Learning)**  
#     Built CNN model with transfer learning achieving 98% accuracy.

#     🔹 **Swiggy Restaurant Recommendation System**  
#     Built recommendation system using cosine similarity and Scikit-learn.
#     """)

#     st.subheader("Education")
#     st.write("""
#     **B.Tech – Information Technology**  
#     Mahendra Institute of Technology, Namakkal (2024)

#     **Professional & Master – Data Science**  
#     IIT Madras (2025)
#     """)

#     st.subheader("Certifications")
#     st.write("""
#     ✔ SQL Server – GUVI  
#     ✔ Machine Learning on AWS – GUVI  
#     ✔ GitHub – GUVI
#     """)

#     st.write("---")
#     st.subheader("Download Resume")

#     try:
#         with open("resume.pdf", "rb") as file:
#             st.download_button(
#                 label="⬇ Download PDF Resume",
#                 data=file,
#                 file_name="Prakash_Resume.pdf",
#                 mime="application/pdf"
#             )
#     except:
#         st.error("Resume file not found. Please add resume.pdf to project folder.")

# # CONTACT
# elif page == "Contact":
#     st.title("📬 Contact")
#     st.write("📧 Email: prakashmanisathiya@gmail.com")
#     st.write("🔗 GitHub: https://github.com/PRAKI-A")
#     st.write("🔗 LinkedIn: https://www.linkedin.com/in/prakash-mani-maran-55b803330/")

#     st.write("### Send me a message")
#     name = st.text_input("Your Name")
#     msg = st.text_area("Message")
#     if st.button("Send"):
#         st.success("Message sent successfully! (demo)")
    




import streamlit as st

st.set_page_config(page_title="Prakash | Data Scientist Portfolio", page_icon="📊", layout="wide")

st.sidebar.title("📌 Navigation")
page = st.sidebar.radio("Go to", ["Home", "About", "Skills", "Projects", "Resume", "Contact"])

# HOME
if page == "Home":
    st.title("👋 Hi, I'm Prakash")
    st.subheader("Aspiring Data Scientist")
    st.write("I build data-driven and AI solutions using Python, Machine Learning, and Streamlit.")
    
# ABOUT
elif page == "About":
    st.title("👨‍💻 About Me")
    st.write("""
    Entry-level Python & Generative AI Developer with strong foundation in Python, 
    machine learning, and data analysis. Passionate about solving real-world problems 
    using data and AI.
    """)

# SKILLS
elif page == "Skills":
    st.title("🧠 Skills")
    st.write("""
    **Programming:** Python, SQL  
    **Data:** Pandas, NumPy  
    **ML:** Scikit-learn, TensorFlow  
    **GenAI:** LLMs, Prompt Engineering  
    **Tools:** Streamlit, GitHub
    """)

# PROJECTS
elif page == "Projects":
    st.title("📊 Projects")

    st.subheader("CNC Milling Fault Detection")
    st.write("Built ANN model achieving 92% accuracy.")

    st.subheader("Fish Image Classification")
    st.write("CNN + Transfer Learning model with 98% accuracy.")

    st.subheader("Swiggy Recommendation System")
    st.write("Cosine similarity-based recommendation system.")

# RESUME
elif page == "Resume":
    st.title("📄 Resume")
    st.write("Download my resume below:")

    try:
        with open("resume.pdf", "rb") as file:
            st.download_button("⬇ Download Resume", file, "Prakash_Resume.pdf", "application/pdf")
    except:
        st.error("Please add resume.pdf in the same folder.")

# CONTACT
elif page == "Contact":
    st.title("📬 Contact")
    st.write("📧 prakashmanisathiya@gmail.com")
    st.write("🔗 GitHub: https://github.com/PRAKI-A")
    st.write("🔗 LinkedIn: https://linkedin.com/in/prakash-mani-maran-55b803330")
    