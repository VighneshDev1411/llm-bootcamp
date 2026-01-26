# Day 1 Interview Questions & Answers

## Q1: What is an LLM?

**Answer:**
An LLM is a large language model - basically a very smart text prediction system. It predicts what words should come next based on patterns it learned from billions of text examples. Think of it like autocomplete on your phone, but extremely advanced. It doesn't actually 'know' things or 'think' - it just predicts the most likely next words based on patterns.

**Key points to remember:**
- Text predictor
- Learned from massive amounts of text
- Doesn't truly "know" or "understand"

---

## Q2: Why do LLMs need conversation history?

**Answer:**
LLMs are stateless - they don't remember anything between API calls. Each API call is completely independent. If you want the LLM to 'remember' previous messages, YOU must send the entire conversation history with every new request. Without conversation history, it's like talking to someone with amnesia - they forget everything after each sentence.

**Key points:**
- LLMs = no memory between calls
- Developer must send full conversation
- Each call is independent

---

## Q3: Explain this message object:
```python
{"role": "user", "content": "Hello"}
```

**Answer:**
This is a message object with two parts:
- `role`: Who is speaking. Can be 'user' (the human), 'assistant' (the LLM), or 'system' (instructions for the LLM)
- `content`: The actual text of the message

So this means: a human user said 'Hello'

**Key points:**
- role = who's talking
- content = what they said
- 3 roles: user, assistant, system

---

## Q4: What's wrong with this code? How would you fix it?
```python
response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=[
        {"role": "user", "content": "What's my name?"}
    ]
)
print(response)  # User told their name in previous call
```

**Answer:**
The problem: The code is asking 'What's my name?' but there's no conversation history. The LLM can't know the name because it wasn't included in this messages array. The 'previous call' doesn't matter - LLMs don't remember previous API calls.

**Two issues:**
1. No conversation history sent
2. Printing the entire response object instead of just the text

**Fix:**
```python
messages = [
    {"role": "user", "content": "My name is Vignesh"},
    {"role": "assistant", "content": "Nice to meet you!"},
    {"role": "user", "content": "What's my name?"}
]

response = client.chat.completions.create(
    model="gpt-3.5-turbo",
    messages=messages
)

print(response.choices[0].message.content)  # Extract just the text
```

**Key lesson:** Always send conversation history, always extract `.choices[0].message.content`

---

## Q5: Chatbot gets slow after 10 messages. Why and how to fix?

**Answer:**
The problem is likely the conversation history getting too long. Every message (user + assistant) adds tokens. After 10 exchanges, you might have 500-1000 tokens in history. The more tokens you send, the slower and more expensive each API call becomes.

**Solutions:**
1. **Truncate history** - Only keep last 10 messages
2. **Summarize old messages** - Compress old conversation into summary
3. **Use streaming** - Show response word-by-word instead of waiting for full response
4. **Check token count** - Monitor and limit context size

**Code example:**
```python
# Only keep last 10 messages
if len(messages) > 10:
    messages = messages[-10:]
```

**Key lesson:** More history = slower + more expensive. Manage history size.

---

## Q6: User says "chatbot forgot everything!" - What are 3 possible reasons?

**Answer:**

**Reason 1: Not sending conversation history**
- Code isn't appending messages to the history list
- Or sending empty messages array

**Reason 2: History getting truncated**
- Code limits history to last N messages
- Old messages are dropped to save costs
- User's important info was in dropped messages

**Reason 3: Session/page refresh**
- User refreshed browser
- Messages list got reset to empty
- No persistent storage (database/localStorage)

**Key lesson:** Memory management is YOUR responsibility, not the LLM's.

---

## Practice Tips

**How to study these:**
1. Read each answer 2-3 times
2. Close the file and explain out loud
3. If you can't explain it, read again
4. Practice explaining to an imaginary interviewer

**Red flags in interviews:**
- Saying "LLMs know things" (they predict, not know)
- Thinking LLMs remember between calls
- Not understanding conversation history
- Not knowing about tokens and cost

**Green flags in interviews:**
- Explaining LLMs as predictors
- Understanding statelessness
- Knowing how to manage conversation history
- Being aware of token costs and limits
