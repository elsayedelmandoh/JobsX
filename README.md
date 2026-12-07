# JobsX

A KivyMD phone-sized app for a job board, with a socket server for sign-up and login.

## What is here

| Path | What it is |
| --- | --- |
| `main.py` | KivyMD app: `Main`, `Login`, `Signup` and `Home` screens in a `ScreenManager`, window fixed at 400x600 |
| `main.kv` | The Kivy language layout for those four screens |
| `socket_client.py` | Client side of the login/sign-up exchange |
| `socket_server.py` | Threaded server on `127.0.0.1:4444` that reads a JSON payload and branches on the `Phone` field |
| `Designs/` | Screen designs (`imgs/`), the UI diagram PDF and a short notes file |
| `data/` | Photos and screenshots used while building the app |
| `Imgs/` | Background and UI images |

## Running the app

```bash
pip install kivymd
python main.py
```

The app loads `main.kv` from the working directory, so run it from the repository root.

## State of the server

`socket_server.py` accepts connections in threads, decodes the JSON, and calls `self.register()` when the payload has a `Phone` value and `self.login()` otherwise. Both of those methods are placeholders in the file, so the server runs but does not yet store or check any account.

---

Elsayed Elmandoh - NLP/LLM Engineer - [elsayedelmandoh.github.io](https://elsayedelmandoh.github.io/)
