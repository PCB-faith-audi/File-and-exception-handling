# 📁✨ File Handling & Exception Handling (Python)

## 🌟 Overview
This mini project demonstrates **Python file handling** 🗂️ and **exception handling** 🛡️ by reading text from an input file, processing it, and writing results to an output file.

You’ll practice key skills like:
- 📖 Reading from files (`read()`)
- ✍️ Writing to files (`write()`)
- 🔤 Text processing (uppercase conversion)
- 🔢 Word counting
- 🧯 Handling common errors safely with `try/except`

---

## 🎯 Project Goal
Build a program that:
- 📝 Reads text from `input.txt`
- 🔢 Counts how many words are in the file
- 🔠 Converts the text to **UPPERCASE**
- 🧾 Writes the uppercase text **and** the word count to `output.txt`
- ✅ Prints a success message when finished

---

## 🧩 Files In This Repo
- 📄 `file-operations.py` ➜ main script that reads, processes, and writes files
- 📄 `exception-handling.py` ➜ extra notes/examples for try/except basics
- 📄 `input.txt` ➜ your input text (at least 5 lines) 🧾
- 📄 `output.txt` ➜ generated output file ✅

---

## ⚙️ Requirements
- 🐍 Python 3.x
- 💻 Works on Linux / Windows / macOS

---

## 🚀 How To Run
1. 🧾 Ensure `input.txt` exists and contains at least **5 lines** of text
2. ▶️ Run the program:

```bash
python file-operations.py
```

3. ✅ After it runs, you should see a success message and a new/updated `output.txt`

---

## 🧠 What The Script Does (Step-by-Step)
- 📥 Opens `input.txt` and reads the whole file as a string
- 🔠 Converts the text to uppercase using `.upper()`
- 🔢 Counts words using `len(text.split())` (splits on whitespace)
- 📝 Writes:
  - 🧾 The uppercase content
  - 🔢 The word count summary
  into `output.txt`

---

## 🧪 Example Output Format (output.txt)
```text
PROCESSED TEXT (UPPERCASE):
==============================
YOUR TEXT IN UPPERCASE...
==============================

Word Count: 31
```

---

## 🛡️ Error Handling Included
The script is designed to handle common issues like:
- 📭 Missing `input.txt` (FileNotFoundError)
- 🔒 Permission problems (PermissionError)
- 🧱 Other file/OS issues (OSError)

---

## 🧰 Tips & Customization
- ✏️ Change the content of `input.txt` anytime and rerun to regenerate `output.txt`
- ➕ Want to extend it? Try adding:
  - 🔡 Character count
  - 📏 Line count
  - 🔎 Most common words
  - 🧹 Remove punctuation before counting

---

## 🏁 Success Checklist
- ✅ `input.txt` has 5+ lines 🧾
- ✅ Program reads the file 📖
- ✅ Program converts text to uppercase 🔠
- ✅ Program counts words correctly 🔢
- ✅ Program writes to `output.txt` 📝
- ✅ Program prints a success message ✅

---

## 🙌 Author
- 👤 Faith

---

## 📅 Date
- 🗓️ January 16, 2026
