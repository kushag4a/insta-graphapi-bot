# Instagram AI Image Automation Bot 

A fully automated, 100% free Python bot that generates AI concept art and publishes it directly to an Instagram Business account using the Meta Graph API.

## Features
* **Free AI Generation**: Uses the Pollinations.ai image endpoint (no API keys or credits required).
* **Omnichannel Engagement**: Automatically checks and replies to recent comments and Direct Messages to maintain account health.
* **Humanized Delays**: Incorporates randomized sleep cycles (24-48 hours) between posts to prevent Meta from flagging the account as spam.
* **Auto-Publishing**: Creates media containers and publishes standard feed posts directly to Instagram.

## Setup
1. Clone the repository.
2. Create a `.env` file in the root directory.
3. Add your Meta API credentials:
   ```text
   IG_ACCOUNT_ID=your_id_here
   ACCESS_TOKEN=your_token_here