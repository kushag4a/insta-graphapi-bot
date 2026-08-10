# Instagram AI Reels Auto-Poster

A fully automated Python script that generates unique AI videos and publishes them to Instagram Reels via the Meta Graph API. 

Designed to mimic human behavior, this bot randomizes its posting schedule, automatically replies to user comments, and handles incoming Direct Messages. It utilizes the [Pollinations.ai](https://pollinations.ai/) free API for text-to-video generation.
you 

## Features
* **Automated Content Generation:** Dynamically builds prompts based on customizable lists (Subjects, Environments, Aesthetics, Camera Angles).
* **Self-Learning Engagement:** Reads your past posts to see which aesthetics got the most likes/comments, and adjusts future prompts to match what your audience prefers.
* **Auto-Replies:** Automatically replies to new comments on your latest post and answers unread DMs.
* **Anti-Spam Sleep Cycles:** Randomizes wait ti# 🤖 Instagram AI Reels Auto-Poster

A fully automated Python script that generates unique AI videos and publishes them to Instagram Reels via the Meta Graph API. 

Designed to mimic human behavior, this bot randomizes its posting schedule, automatically replies to user comments, and handles incoming Direct Messages. It utilizes the [Pollinations.ai](https://pollinations.ai/) free API for text-to-video generation.

## Features
* **Omnichannel Content Randomizer:** The bot acts like a real human by diversifying its content. Every cycle, it randomly selects a content type:
  * 🎥 **Reels (50%):** Generates an AI video (9:16) and pushes to the Reels tab.
  * 🖼️ **Feed Posters (30%):** Generates a high-res portrait image (4:5) for the main grid.
  * 📱 **Stories (20%):** Generates a full-screen vertical image (9:16) and pushes straight to Instagram Stories.
* **Automated Content Generation:** Dynamically builds prompts based on customizable lists (Subjects, Environments, Aesthetics, Camera Angles).
* **Self-Learning Engagement:** Reads your past posts to see which aesthetics got the most likes/comments, and adjusts future prompts to match what your audience prefers.
* **Auto-Replies:** Automatically replies to new comments on your latest post and answers unread DMs.
* **Anti-Spam Sleep Cycles:** Randomizes wait times between 24 and 48 hours to keep your Meta Developer account in good standing.



## Setup Instructions

### 1. Prerequisites
You need a Meta Developer Account, a Facebook Page, and a connected Instagram Professional/Business account. 
You will need to generate a Graph API Access Token with the following permissions:
* `instagram_basic`
* `instagram_content_publish`
* `pages_read_engagement`
* `pages_show_list`
* `business_management`
* `instagram_manage_comments`
* `instagram_manage_messages`

### 2. Installation
Clone this repository and install the required dependencies:
```bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd YOUR_REPO_NAME
pip install requests python-dotenvmes between 24 and 48 hours to keep your Meta Developer account in good standing.

## Setup Instructions

### 1. Prerequisites
You need a Meta Developer Account, a Facebook Page, and a connected Instagram Professional/Business account. 
You will need to generate a Graph API Access Token with the following permissions:
* `instagram_basic`
* `instagram_content_publish`
* `pages_read_engagement`
* `pages_show_list`
* `business_management`
* `instagram_manage_comments`
* `instagram_manage_messages`

### 2. Installation
Clone this repository and install the required dependencies:
```bash
git clone [https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git](https://github.com/YOUR_USERNAME/YOUR_REPO_NAME.git)
cd YOUR_REPO_NAME
pip install requests python-dotenv