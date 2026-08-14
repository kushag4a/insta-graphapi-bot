import os
import random
import requests
import urllib.parse
import time
from dotenv import load_dotenv

# Load private credentials from the .env file
load_dotenv()
IG_ACCOUNT_ID = os.getenv('IG_ACCOUNT_ID')
ACCESS_TOKEN = os.getenv('ACCESS_TOKEN')

# ==========================================
# 🎨 CONTENT CUSTOMIZATION AREA
# ==========================================
main_subjects = [
    "futuristic hover-sedan", "cyberpunk muscle car", "concept electric hypercar", 
    "off-road lunar rover", "matte black stealth SUV", "retro-futuristic sports coupe",
    "solar-powered racing drone car", "post-apocalyptic armored buggy",
    "sleek minimal luxury EV", "neon-lit drift tuner car", "levitating transport pod"
]

environments = [
    "navigating a neon-lit futuristic city", "parked inside a hand-painted digital landscape",
    "drifting on a wet canyon road", "exploring a vibrant nature pack environment",
    "speeding across a vast desert highway", "displayed in a stark white studio",
    "submerged in a glowing underwater tunnel", "driving on a bridge above the clouds"
]

aesthetics = [
    "highly stylized low-poly object", "beautiful hand-painted design",
    "hyper-realistic 8k render with cinematic lighting", "isometric game engine render",
    "synthwave aesthetic with vibrant magenta and cyan", "gritty dieselpunk style",
    "clean futuristic minimalist design", "cell-shaded anime style"
]

camera_angles = [
    "shot from a dramatic low angle", "drone top-down view", 
    "close-up macro shot on the headlights", "wide-angle tracking shot", 
    "dutch angle dynamic action shot"
]

comment_replies = [
    "Glad you like it! 🚀", "Appreciate the support!",
    "More designs coming soon 🎨", "Thanks! Which part is your favorite?"
]

dm_replies = [
    "Hey! Thanks for reaching out. I'm currently working on the next post, but I'll get back to you soon! ✨",
    "Hello! I appreciate the message. I'm away right now, but I'll reply properly later today.",
]

# ==========================================
# 🤖 BOT LOGIC & API CALLS
# ==========================================

def analyze_engagement():
    url = f"https://graph.facebook.com/v20.0/{IG_ACCOUNT_ID}/media?fields=id,caption,like_count,comments_count&access_token={ACCESS_TOKEN}"
    response = requests.get(url).json()
    if 'data' not in response or not response['data']: return None
        
    best_post = None
    max_score = -1
    for post in response['data']:
        score = post.get('like_count', 0) + post.get('comments_count', 0)
        if score > max_score:
            max_score = score
            best_post = post
            
    if best_post: return best_post.get('caption', '')
    return None

def generate_prompt(winning_caption):
    subject = random.choice(main_subjects)
    env = random.choice(environments)
    aes = random.choice(aesthetics)
    angle = random.choice(camera_angles)
    return f"A {subject} {env}. {angle}. {aes}. No text, no logos."

def auto_reply_to_latest_comment():
    print("Checking for recent comments to reply to...")
    media_url = f"https://graph.facebook.com/v20.0/{IG_ACCOUNT_ID}/media?fields=id&access_token={ACCESS_TOKEN}"
    media_response = requests.get(media_url).json()
    if 'data' not in media_response or not media_response['data']: return
        
    latest_post_id = media_response['data'][0]['id']
    comments_url = f"https://graph.facebook.com/v20.0/{latest_post_id}/comments?access_token={ACCESS_TOKEN}"
    comments_response = requests.get(comments_url).json()
    
    if 'data' in comments_response and comments_response['data']:
        random_comment = random.choice(comments_response['data'])
        comment_id = random_comment['id']
        reply_url = f"https://graph.facebook.com/v20.0/{comment_id}/replies"
        reply_message = random.choice(comment_replies)
        requests.post(reply_url, data={'message': reply_message, 'access_token': ACCESS_TOKEN})

def auto_reply_to_dm():
    print("Checking inbox for new Direct Messages...")
    conv_url = f"https://graph.facebook.com/v20.0/{IG_ACCOUNT_ID}/conversations?platform=instagram&access_token={ACCESS_TOKEN}"
    conv_response = requests.get(conv_url).json()
    
    if 'data' in conv_response and conv_response['data']:
        conv_id = conv_response['data'][0]['id']
        messages_url = f"https://graph.facebook.com/v20.0/{conv_id}/messages?fields=message,from&access_token={ACCESS_TOKEN}"
        messages_response = requests.get(messages_url).json()
        
        if 'data' in messages_response and messages_response['data']:
            latest_message = messages_response['data'][0]
            sender_id = latest_message.get('from', {}).get('id')
            
            if sender_id and sender_id != IG_ACCOUNT_ID:
                reply_url = f"https://graph.facebook.com/v20.0/me/messages?access_token={ACCESS_TOKEN}"
                reply_payload = {"recipient": {"id": sender_id}, "message": {"text": random.choice(dm_replies)}}
                requests.post(reply_url, json=reply_payload)

# --- Main Automation Loop (Free Image-Only Version) ---
if __name__ == "__main__":
    print("🤖 Starting Instagram AI Image Automation Bot...")

    while True:
        print("\n--- Initiating New Cycle ---")
        
        # 1. Engage with the community
        auto_reply_to_latest_comment()
        auto_reply_to_dm()
        
        # 2. Humanized delay before posting (15 to 45 minutes)
        delay = random.randint(900, 2700)
        print(f"Delaying post for {delay / 60:.1f} minutes to mimic human behavior...")
        time.sleep(delay)
        
        # 3. Analyze and Generate 
        print("Generating new content...")
        winning_caption = analyze_engagement()
        prompt_text = generate_prompt(winning_caption)
        encoded_prompt = urllib.parse.quote(prompt_text)
        
        caption = f"Generated by AI: {prompt_text}\n\n#aiart #automation #conceptcar"
        
        # Use Pollinations Free Image Endpoint (4:5 Portrait Ratio)
        media_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=1080&height=1350&nologo=true"
        
        container_payload = {
            'access_token': ACCESS_TOKEN,
            'image_url': media_url, 
            'caption': caption
        }

        # Pre-load to ensure the AI image finishes generating before we ping Meta
        print("Waiting for AI to render the POST...")
        try:
            requests.get(media_url, timeout=120)
            print("Render successful!")
        except requests.exceptions.RequestException as e:
            print(f"Error fetching AI media: {e}. Skipping cycle.")
            time.sleep(3600)
            continue 

        # 4. Create Meta Container
        print("Creating POST media container...")
        container_url = f"https://graph.facebook.com/v20.0/{IG_ACCOUNT_ID}/media"
        container_response = requests.post(container_url, data=container_payload).json()

        if 'id' in container_response:
            creation_id = container_response['id']
            print(f"Container created! ID: {creation_id}")
            
            # Images process almost instantly on Meta's end
            time.sleep(5)
            
            # 5. Publish the Content
            print("Publishing POST...")
            publish_url = f"https://graph.facebook.com/v20.0/{IG_ACCOUNT_ID}/media_publish"
            publish_payload = {'creation_id': creation_id, 'access_token': ACCESS_TOKEN}
            publish_response = requests.post(publish_url, data=publish_payload).json()
            
            if 'id' in publish_response:
                print(f"✅ Success! POST published with ID: {publish_response['id']}")
            else:
                print("🚨 API ERROR: Failed to publish POST!")
                print(publish_response)
        else:
            print("🚨 API ERROR: Failed to create POST container!")
            print(container_response)
        
        # 6. Sleep for 24 to 48 hours to prevent spam flags and keep the account safe
        sleep_seconds = random.randint(86400, 172800)
        print(f"Cycle complete. Hibernating for {sleep_seconds / 3600:.1f} hours...\n")
        time.sleep(sleep_seconds)