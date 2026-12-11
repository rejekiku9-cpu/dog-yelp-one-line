import os

def write_entry():
    text = "★★★★☆ — He talks to 'Slack' more than to me, so I sat on his laptop mid-standup and got applauded. My butt outperformed his quarterly goals. Docked one star: no treats were awarded."

    os.makedirs('/output', exist_ok=True)
    with open('/output/entry.txt', 'w') as f:
        f.write(text)

if __name__ == '__main__':
    write_entry()