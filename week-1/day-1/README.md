# Week 1 - Day 1: First LLM Call & Chatbot

## What I Built
A chatbot that remembers conversation history using OpenAI's GPT-3.5-turbo.

## What I Learned
1. **LLMs are text predictors** - they predict the next text based on input
2. **API calls** - how to send messages and get responses
3. **Conversation history** - LLMs don't remember, YOU must manage history
4. **Message roles** - user, assistant, system
5. **Tokens** - pricing and limits are based on tokens

## Key Code Concepts
- `client.chat.completions.create()` - makes API calls
- `messages=[]` - stores conversation history
- `messages.append()` - adds messages to history
- Each message has `role` and `content`

## Results
Built a working chatbot that:
- Remembers user's name
- Remembers facts from conversation
- Responds contextually

## Tokens Used
- Average per call: ~35 tokens
- Cost: ~$0.00002 per call (very cheap!)