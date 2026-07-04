import streamlit as st
from pathlib import Path
import os

# ---------------- Page Configuration ---------------- #
st.set_page_config(
    page_title="File Handling CRUD",
    page_icon="📂",
    layout="centered"
)

st.title("📂 File Handling CRUD Application")
st.write("Manage your files and folders easily.")

# ---------------- Sidebar ---------------- #
option = st.sidebar.selectbox(
    "📌 Select Operation",
    (
        "Create File",
        "Read File",
        "Update File",
        "Delete File",
        "Rename File",
        "Create Folder",
        "Delete Folder",
    ),
)

# ---------------- CREATE FILE ---------------- #
if option == "Create File":

    st.header("📄 Create File")

    filename = st.text_input("Enter filename (Example: notes.txt)")
    content = st.text_area("Enter file content")

    if st.button("Create File"):

        if filename == "":
            st.warning("Please enter a filename.")

        else:
            path = Path(filename)

            if path.exists():
                st.error("File already exists.")

            else:
                with open(filename, "w") as file:
                    file.write(content)

                st.success("✅ File created successfully!")

# ---------------- READ FILE ---------------- #
elif option == "Read File":

    st.header("📖 Read File")

    filename = st.text_input("Enter filename")

    if st.button("Read File"):

        if filename == "":
            st.warning("Please enter a filename.")

        else:
            path = Path(filename)

            if path.exists():

                with open(filename, "r") as file:
                    data = file.read()

                st.success("File opened successfully.")

                st.text_area("File Content", value=data, height=250)

            else:
                st.error("File does not exist.")

# ---------------- UPDATE FILE ---------------- #
elif option == "Update File":

    st.header("✏ Update File")

    filename = st.text_input("Enter filename")

    content = st.text_area("Enter new content")

    if st.button("Update File"):

        if filename == "":
            st.warning("Please enter a filename.")

        else:
            path = Path(filename)

            if path.exists():

                with open(filename, "a") as file:
                    file.write(content)

                st.success("✅ File updated successfully!")

            else:
                st.error("File does not exist.")

# ---------------- DELETE FILE ---------------- #
elif option == "Delete File":

    st.header("🗑 Delete File")

    filename = st.text_input("Enter filename")

    if st.button("Delete File"):

        if filename == "":
            st.warning("Please enter a filename.")

        else:
            path = Path(filename)

            if path.exists():

                os.remove(filename)

                st.success("✅ File deleted successfully!")

            else:
                st.error("File does not exist.")

# ---------------- RENAME FILE ---------------- #
elif option == "Rename File":

    st.header("📝 Rename File")

    old_name = st.text_input("Current filename")

    new_name = st.text_input("New filename")

    if st.button("Rename File"):

        if old_name == "" or new_name == "":
            st.warning("Please fill both fields.")

        else:
            path = Path(old_name)

            if path.exists():

                os.rename(old_name, new_name)

                st.success("✅ File renamed successfully!")

            else:
                st.error("File does not exist.")

# ---------------- CREATE FOLDER ---------------- #
elif option == "Create Folder":

    st.header("📁 Create Folder")

    folder = st.text_input("Folder name")

    if st.button("Create Folder"):

        if folder == "":
            st.warning("Please enter folder name.")

        else:

            path = Path(folder)

            if path.exists():

                st.error("Folder already exists.")

            else:

                os.mkdir(folder)

                st.success("✅ Folder created successfully!")

# ---------------- DELETE FOLDER ---------------- #
elif option == "Delete Folder":

    st.header("🗑 Delete Folder")

    folder = st.text_input("Folder name")

    if st.button("Delete Folder"):

        if folder == "":
            st.warning("Please enter folder name.")

        else:

            if os.path.exists(folder):

                try:
                    os.rmdir(folder)
                    st.success("✅ Folder deleted successfully!")

                except OSError:
                    st.error("Folder is not empty. Delete its contents first.")

            else:
                st.error("Folder does not exist.")

# ---------------- Footer ---------------- #
st.markdown("---")
st.caption("Developed using ❤️ Python + Streamlit")