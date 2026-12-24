# Read a background result in Streamlit

How often do two dice add up to seven? Start the simulation in another
terminal so it can finish even when you close Streamlit. The page only
reads the answer. Opening another tab never starts another simulation.

Use Python 3.11+ in a virtual environment. Start in a fresh copy of this
folder and keep it private. Run the following in one terminal.

```sh
python -m pip install -r requirements.txt
python -m streamlit run main.py --server.address 127.0.0.1
```

Open the local page. In another terminal in the same folder run

```sh
python worker.py
```

While the tab is open, only the [fragment](https://docs.streamlit.io/develop/api-reference/execution-flow/st.fragment)
checks for a result every two seconds. **Check now** checks immediately.
Once the file appears, a full rerun replaces the fragment with the result
and stops the timer. Expect about 16.7%. Stop Streamlit with Ctrl+C and
restart it to see the same report.

The worker writes a temporary file and renames it in the same directory
so the UI never reads half a report. Swap in any worker that publishes
a small, non-sensitive JSON object as `result.json` in the same way.
Use one writer and a fresh folder per job. Everyone who can reach
the page sees the same result. If the worker fails, check its terminal.
