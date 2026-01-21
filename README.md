# AI Podcast Clipper

![alt text](thumbnail.png)

[Link to video](https://youtu.be/PeFZcvWucoU)

[Discord and more](https://www.andreastrolle.com/)

## Overview

Hi 🤙 In this project, you'll build a SaaS application that converts full podcasts into viral short-form clips ready for YouTube Shorts or TikTok. The tool uses different AI models to transcribe the video, automatically detect the most engaging moments in podcasts and create clips cropped to the active speaker's face. You'll learn how to build a complete production-ready SaaS with user authentication, a credit-based payment system using Stripe, and background processing queues to handle user load. All services used in this project are free, so you won't have to pay anything to follow along. We'll use technologies such as Next.js 15, React, Typescript, Tailwind CSS, ShadCN, Auth.js, Python, FastAPI, Stripe, Modal, Inngest, S3 on AWS, and more

Features:

- 🎬 Auto-detection of viral moments in podcasts (stories, questions, etc.)
- 🔊 Automatically added subtitles on clips
- 📝 Transcription with m-bain/whisperX
- 🎯 Active speaker detection for video cropping with Junhua-Liao/LR-ASD
- 📱 Clips optimized for vertical platforms (TikTok, YouTube Shorts)
- 🎞️ GPU-accelerated video rendering with FFMPEGCV
- 🧠 LLM-powered viral moment identification with Gemini 2.5 Pro
- 📊 Queue system with Inngest for handling user load
- 💳 Credit-based system
- 💰 Stripe integration for credit pack purchases
- 👤 User authentication system
- 📱 Responsive Next.js web interface
- 🎛️ Dashboard to upload podcasts and see clips
- ⏱️ Inngest for handling long-running processes
- ⚡ Serverless GPU processing with Modal
- 🌐 FastAPI endpoint for podcast processing
- 🎨 Modern UI with Tailwind CSS & Shadcn UI

## Setup

Follow these steps to install and set up the project.

### Clone the Repository

```bash
git clone --recurse-submodules https://github.com/Andreaswt/ai-podcast-clipper-saas.git
```

### Install Python

Download and install Python if not already installed. Use the link below for guidance on installation:
[Python Download](https://www.python.org/downloads/)

Create a virtual environment with **Python 3.12**.

### Backend

Navigate to backend folder:

```bash
cd ai-podcast-clipper-backend
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Clone the [LR-ASD](https://github.com/Junhua-Liao/LR-ASD) repo into the backend folder, and rename the folder asd:

```bash
git clone https://github.com/Junhua-Liao/LR-ASD.git
```

Modal setup:

```bash
modal setup
```

Run on Modal:

```bash
modal run main.py
```

Deploy backend:

```bash
modal deploy main.py
```

### Frontend

Install dependencies:

```bash
cd ai-podcast-clipper-frontend
npm i
```

Run:

```bash
npm run dev
```

### Queue

Run the local queue development server with Inngest:

```bash
cd ai-podcast-clipper-frontend
npm run inngest-dev
```

## Backblaze B2 Setup

To set up Backblaze B2 for storage, follow these steps:

1.  **Create a Backblaze B2 Account**: If you don't have one, sign up at [Backblaze B2](https://www.backblaze.com/b2/cloud-storage.html).
2.  **Create a Bucket**:
    *   Log in to your Backblaze B2 account.
    *   Navigate to "Buckets" and click "Create a Bucket".
    *   Choose a unique bucket name (e.g., `ai-podcast-clipper-bucket`).
    *   Set the bucket to "Public" if you want the generated clips to be publicly accessible without authentication, or "Private" if you plan to serve them through a signed URL or authenticated access. For simplicity in this project, "Public" is often used.
    *   Keep the other settings as default or adjust as needed.
    *   Click "Create Bucket".
3.  **Generate Application Keys**:
    *   Go to "App Keys" in the left navigation.
    *   Click "Add a New Application Key".
    *   You can leave "Key Name" blank or give it a descriptive name.
    *   For "Allow access to Bucket(s)", select the bucket you just created.
    *   For "Type of Access", choose "Read and Write".
    *   Click "Create New Key".
    *   **Important**: Copy the `keyID` and `applicationKey` immediately. These will only be shown once.
4.  **Configure Environment Variables**:
    *   In your project's backend environment variables (e.g., `.env` file), add the following:
        ```
        B2_APPLICATION_KEY_ID="your_key_id"
        B2_APPLICATION_KEY="your_application_key"
        B2_BUCKET_NAME="your_bucket_name"
        B2_BUCKET_REGION="your_bucket_region" # e.g., us-east-005
        ```
    *   You can find your bucket region in the bucket details page (e.g., `s3.us-east-005.backblazeb2.com`). The region is `us-east-005` in this example.
5.  **Install B2 SDK (if not already in requirements.txt)**:
    *   Ensure the `b2sdk` library is installed in your Python environment:
        ```bash
        pip install b2sdk
        ```
    *   (This project's `requirements.txt` should already include it.)

Once configured, your application will be able to upload and retrieve files from your Backblaze B2 bucket.

## Database Setup

By default, this project is configured to use **SQLite** for easy local development.

2. To view your data, run:
   ```bash
   npx prisma studio
   ```

## LLM for viral moment identification

[Create an API key for Gemini](https://ai.google.dev/gemini-api/docs/quickstart?lang=python)

# Videos used for testing / thumbnail

[MI6 Secret Agent Talks About the World's Darkest Secrets](https://www.youtube.com/watch?v=-vMgbJ6WqN4)

[Janney Sanchez | Therapy saved my life, From Rivera to Sanchez , Living in my Moms Shadow | Ep.198](https://www.youtube.com/watch?v=SOG0GmKts_I)
