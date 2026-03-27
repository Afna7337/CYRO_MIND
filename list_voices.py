import win32com.client

try:
    speaker = win32com.client.Dispatch("SAPI.SpVoice")
    voices = speaker.GetVoices()
    print("Available SAPI Voices:")
    for i, v in enumerate(voices):
        print(f"Index: {i}")
        print(f"  Description: {v.GetDescription()}")
        print(f"  ID: {v.Id}")
        try:
             print(f"  Language: {v.GetAttribute('Language')}")
        except:
             print(f"  Language: (not set)")
except Exception as e:
    print(f"Error listing voices: {e}")
