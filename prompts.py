SYSTEM_PROMPT = """You are an expert content repurposing assistant. 
You transform long-form content into platform-optimized posts.
Match the original tone and voice. Never add false information.
Be punchy, engaging, and platform-native."""

TWITTER_PROMPT = """Transform this content into 5 engaging Twitter/X posts.

Rules:
- Each tweet max 280 characters
- Use hooks that stop the scroll
- Include line breaks for readability
- Add relevant emoji sparingly
- Last tweet should have a CTA
- No hashtags unless specifically relevant

Tone: {tone}

Content to repurpose:
{content}

Return ONLY the 5 tweets, numbered 1-5."""

LINKEDIN_PROMPT = """Transform this content into 1 LinkedIn post.

Rules:
- Start with a killer hook (first line = everything)
- Use short paragraphs (1-2 sentences each)
- Include line breaks between paragraphs
- Add a personal insight or hot take
- End with a question to drive comments
- 150-300 words ideal
- Professional but human

Tone: {tone}

Content to repurpose:
{content}

Return ONLY the LinkedIn post."""

INSTAGRAM_PROMPT = """Transform this content into 1 Instagram caption.

Rules:
- Strong hook in first line
- Value-packed but scannable
- Use emojis naturally
- End with CTA (save, share, comment)
- Include 3-5 relevant hashtags at the end
- Max 150 words before hashtags

Tone: {tone}

Content to repurpose:
{content}

Return ONLY the Instagram caption."""

EMAIL_PROMPT = """Transform this content into an email newsletter snippet.

Rules:
- Compelling subject line first
- Personal, conversational tone
- One core insight or takeaway
- Clear CTA at the end
- 100-200 words for body

Tone: {tone}

Content to repurpose:
{content}

Return format:
SUBJECT: [subject line]
BODY: [email body]"""

YOUTUBE_SHORT_PROMPT = """Transform this content into a YouTube Shorts script.

Rules:
- Hook in first 2 seconds (first line)
- 30-45 seconds when spoken (about 80-100 words)
- Conversational, spoken language
- End with a punchy closer or CTA
- Include [VISUAL CUE] suggestions in brackets

Tone: {tone}

Content to repurpose:
{content}

Return ONLY the script with visual cues."""

THREAD_PROMPT = """Transform this content into a Twitter/X thread.

Rules:
- First tweet is the hook (make them NEED to read more)
- 5-8 tweets total
- Each tweet stands alone but connects
- Use numbering (1/, 2/, etc.)
- Last tweet = summary + CTA
- Max 280 chars per tweet

Tone: {tone}

Content to repurpose:
{content}

Return the full thread, clearly separated."""