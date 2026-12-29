# Research Desk
A single-agent AI researcher built with CrewAI, Gemini, DuckDuckGo and Streamlit.

## Files
    ai-research-agent/
    ├── app.py                  the web page
    ├── agent.py                the agent, search tool and model fallback
    ├── requirements.txt        libraries
    ├── .gitignore              keeps your key off GitHub
    ├── README.md
    └── .streamlit/
        ├── config.toml         colours and fonts
        └── secrets.toml.example

## 1. Get an API key
Open https://aistudio.google.com/apikey, sign in and create a key.

## 2. Run on your computer
Install Python 3.12, open a terminal in this folder, then:

    python -m venv venv
    venv\Scripts\activate          (Mac/Linux: source venv/bin/activate)
    pip install -r requirements.txt

Copy `.streamlit/secrets.toml.example` to `.streamlit/secrets.toml`, paste your key in it, then:

    streamlit run app.py

## 3. Upload to GitHub
1. On github.com click **New repository**, name it `ai-research-agent`, create it.
2. Click **uploading an existing file** and drag in app.py, agent.py, requirements.txt and README.md. Commit.
3. Hidden files are easy to miss, so make them by hand: **Add file > Create new file**,
   type `.streamlit/config.toml` as the name, paste the contents, commit. Do the same for `.gitignore`.

Never upload `secrets.toml`.

## 4. Deploy
1. Sign in at https://share.streamlit.io with GitHub.
2. Click **Create app**, choose your repository, branch `main`, file `app.py`.
3. Open **Advanced settings**, pick Python **3.12**, and paste into Secrets:

       GEMINI_API_KEY = "your-real-key"

4. Click **Deploy**. The first build takes several minutes.

## Problems
| What you see | What to do |
|---|---|
| All models are at their limit | Wait, or paste another key in the sidebar |
| API key rejected | Check the Secrets box, including the quotes |
| Web search returned nothing | DuckDuckGo is throttling the server. Wait and retry |
| Build fails | Check that Python is 3.12, then read the log under **Manage app** |

## Good to know
- Free limits apply per Google project, so extra keys from the same project don't add quota.
  Each model has its own limit, which is why switching models helps.
- On the free tier Google may use prompts to improve its products. Don't enter private information.
- With many users, turn on billing in AI Studio. Set a budget alert first.




<img width="975" height="825" alt="image" src="https://github.com/user-attachments/assets/d8f05602-35aa-4382-81af-c70db4ee9c2f" />

<img width="1325" height="1027" alt="image" src="https://github.com/user-attachments/assets/eef6cad6-3b14-468d-8b78-3492de071e77" />

