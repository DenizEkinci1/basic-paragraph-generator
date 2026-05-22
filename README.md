# Paragraph Generator

This is a simple Streamlit app that generates paragraphs using a local Ollama model.

The user enters a topic and selects the paragraph length, tone, writing style, and language. The generated paragraph can also be downloaded as a `.txt` file.

## Features

- Generate paragraphs from a topic
- Choose paragraph length
- Select tone
- Select writing style
- Generate text in multiple languages
- Reduce punctuation if needed
- Download the generated paragraph as a text file

## Technologies Used

- Python
- Streamlit
- Ollama

## Project Structure

```text
.
├── app.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Installation

Clone the repository:

```bash
git clone https://github.com/your-username/your-repository-name.git
cd your-repository-name
```

Create a virtual environment:

```bash
python -m venv venv
```

Activate the virtual environment.

Windows:

```bash
venv\Scripts\activate
```

macOS/Linux:

```bash
source venv/bin/activate
```

Install the dependencies:

```bash
pip install -r requirements.txt
```

## Ollama Setup

This app uses Ollama locally. Make sure Ollama is installed and running.

Pull the Llama 3 model:

```bash
ollama pull llama3
```

## Usage

Run the app:

```bash
streamlit run app.py
```

Then open the local URL shown in the terminal.
