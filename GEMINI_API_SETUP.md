# Getting Your Google Gemini API Key

## Step 1: Go to Google AI Studio

Visit: [https://makersuite.google.com/app/apikey](https://makersuite.google.com/app/apikey)

Or: [https://aistudio.google.com/app/apikey](https://aistudio.google.com/app/apikey)

## Step 2: Sign In

Sign in with your Google account.

## Step 3: Create API Key

1. Click on **"Create API Key"** button
2. Select a Google Cloud project (or create a new one)
3. Click **"Create API key in existing project"** or **"Create API key in new project"**

## Step 4: Copy Your API Key

Your API key will be displayed. Copy it immediately as you won't be able to see it again.

Example format: `AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX`

## Step 5: Add to .env File

1. Open the `.env` file in your project directory
2. Add your API key:

```bash
GOOGLE_API_KEY=AIzaSyXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXXX
```

## Important Notes

- ✅ **Free Tier Available**: Gemini 1.5 Flash has a generous free tier
- ✅ **No Credit Card Required**: You can start using it immediately
- ⚠️ **Keep it Secret**: Never commit your API key to version control
- ⚠️ **Rate Limits**: Free tier has rate limits (60 requests per minute)

## Gemini Models Available

- **gemini-1.5-flash**: Fast, efficient, free tier (default)
- **gemini-1.5-pro**: More capable, higher quality
- **gemini-1.0-pro**: Legacy model

## Troubleshooting

### "API key not valid"
- Make sure you copied the entire key
- Check for extra spaces or newlines
- Regenerate the key if needed

### "Quota exceeded"
- You've hit the free tier rate limit
- Wait a minute and try again
- Consider upgrading to paid tier for higher limits

## Resources

- [Google AI Studio](https://aistudio.google.com/)
- [Gemini API Documentation](https://ai.google.dev/docs)
- [Pricing Information](https://ai.google.dev/pricing)
