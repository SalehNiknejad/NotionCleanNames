# ✨ notion clean names ✨

A simple Python script to clean up unnecessary suffixes from filenames and folder names — especially useful when exporting content from Notion and using it in tools like Obsidian or Logseq.

---

## 🐞 Problem

When exporting from **Notion** in Markdown format, file and folder names often end with long random strings (like hashes or UUIDs), for example:

```

Use a param to get API c183ea12d30946e9a7f37fe341304de7

```

These extra suffixes are unnecessary and make file names messy in other tools.

---

## 🧹 What This Script Does

- 🔍 Recursively walks through all files and folders in the current directory  
- 📝 Detects names longer than 15 characters with a space before the final part  
- ✂️ If the final part looks like a long ID (more than 5 characters), it removes it  
- 📂 Keeps the file extension intact (e.g., `.md`, `.txt`)  
- 📁 Works on both files **and** folders  
- ⚠️ Skips renaming if a file/folder with the new name already exists  

---

## 🚀 How to Use

1. 📥 Place the script (`clean_names.py`) in the root of the directory you want to clean.  
2. 🖥️ Open a terminal in that directory.  
3. ▶️ Run:

```

python clean_names.py

```

---

## 🎯 Example

**Before:**  
- `My Note About Design 7b37f0d6acbe4e9f8281a1dd0b7f96d8.md`  
- `A Folder With Something Inside 1ff05e1ef8a9481398cc3fa9e94ce0d6/`

**After:**  
- `My Note About Design.md`  
- `A Folder With Something Inside`

---

## 🛠️ Requirements

- 🐍 Python 3.x  
- 📦 No external packages required  
