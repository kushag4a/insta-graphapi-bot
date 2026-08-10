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

# XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
# X     CONTENT CUSTOMIZATION AREA      X
# XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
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
    "Glad you like it!", "Appreciate the support!",
    "More designs coming soon", "Thanks! Which part is your favorite?"
]

dm_replies = [
    "Hey! Thanks for reaching out. I'm currently working on the next post, but I'll get back to you soon!",
    "Hello! I appreciate the message. I'm away right now, but I'll reply properly later today.",
]

# XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
# X     BOT LOGIC & API CALLS      X    
# XXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX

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

# --- Main Automation Loop ---
if __name__ == "__main__":
    print("Starting Instagram Omnichannel AI Automation...")

    while True:
        print("\n--- Initiating New Cycle ---")
        
        auto_reply_to_latest_comment()
        auto_reply_to_dm()
        
        delay = random.randint(900, 2700)
        print(f"Delaying post for {delay / 60:.1f} minutes...")
        time.sleep(delay)
        
        print("Generating new content...")
        winning_caption = analyze_engagement()
        prompt_text = generate_prompt(winning_caption)
        encoded_prompt = urllib.parse.quote(prompt_text)
        
        # THE OMNICHANNEL RANDOMIZER 
        # Weights: 50% chance of REEL, 30% chance of POST, 20% chance of STORY
        post_type = random.choices(['REEL', 'POST', 'STORY'], weights=[50, 30, 20])[0]
        print(f"Content Type Selected: {post_type}")

        caption = f"Generated by AI: {prompt_text}\n\n#aiart #automation #conceptcar"
        container_payload = {'access_token': ACCESS_TOKEN}

        # Configure the payload based on the selected post type
        if post_type == 'REEL':
            media_url = f"https://gen.pollinations.ai/video/{encoded_prompt}?aspectRatio=9:16"
            container_payload.update({'media_type': 'REELS', 'video_url': media_url, 'caption': caption + " #reels", 'share_to_feed': 'true'})
        elif post_type == 'STORY':
            # Stories use 9:16 images and do not support API captions
            media_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=1080&height=1920&nologo=true"
            container_payload.update({'media_type': 'STORIES', 'image_url': media_url})
        else: # POST (Standard Feed Poster)
            # Feed posts use 4:5 portrait images
            media_url = f"https://image.pollinations.ai/prompt/{encoded_prompt}?width=1080&height=1350&nologo=true"
            container_payload.update({'image_url': media_url, 'caption': caption})

        # Pre-load to prevent Meta errors
        print(f"Waiting for AI to render the {post_type}...")
        try:
            requests.get(media_url, timeout=120)
            print("Render successful!")
        except requests.exceptions.RequestException as e:
            print(f"Error fetching AI media: {e}. Skipping cycle.")
            time.sleep(3600)
            continue 

        print(f"Creating {post_type} media container...")
        container_url = f"https://graph.facebook.com/v20.0/{IG_ACCOUNT_ID}/media"
        container_response = requests.post(container_url, data=container_payload).json()

        if 'id' in container_response:
            creation_id = container_response['id']
            print(f"Container created! ID: {creation_id}")
            
            # Only Reels/Videos require Meta server processing time
            if post_type == 'REEL':
                print("Waiting for Meta to process the video...")
                status_url = f"https://graph.facebook.com/v20.0/{creation_id}?fields=status_code&access_token={ACCESS_TOKEN}"
                
                while True:
                    time.sleep(15)
                    status_res = requests.get(status_url).json()
                    status = status_res.get('status_code')
                    if status == 'FINISHED':
                        print("Video processing finished!")
                        break
                    elif status == 'ERROR':
                        print("Error processing video on Meta's end.")
                        break
            else:
                # Images process almost instantly, just wait 10 seconds to be safe
                time.sleep(10)
                status = 'FINISHED'
            
            # Publish the content
            if status == 'FINISHED':
                print(f"Publishing {post_type}...")
                publish_url = f"https://graph.facebook.com/v20.0/{IG_ACCOUNT_ID}/media_publish"
                publish_payload = {'creation_id': creation_id, 'access_token': ACCESS_TOKEN}
                publish_response = requests.post(publish_url, data=publish_payload).json()
                
                if 'id' in publish_response:
                    print(f"Success! {post_type} published with ID: {publish_response['id']}")
        
        sleep_seconds = random.randint(86400, 172800)
        print(f"Cycle complete. Hibernating for {sleep_seconds / 3600:.1f} hours...\n")
        time.sleep(sleep_seconds)