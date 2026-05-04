# Fitness Agent AI 🏋🏼

## An AI-powered interactive CLI fitness coach built with OpenAI Agent SDK.

**Tom the Fit Agent** is built to assist you in reaching your fitness goals by asking thoughtful intake questions and building a 12 week program that is tailored to your needs.

The fitness agent is designed to ask a series of questions that paints a picture of your fitness coaching needs, but **please ask for adjustments** if something doesn't quite feel right for you.  For instance, if the agent offers a specific program that you don't like, ask it to refactor the program and give some context as to why.  

Like any (human) fitness coach, the first program suggested may not be perfect and that's okay.  In the beginning you're getting to know one another and then overtime the coach will learn your needs and improve.

---

## Getting Started 🚀

---

### Requirements 📦

- [Docker](https://www.docker.com/)
- An [OpenAI API key](https://platform.openai.com/api-keys)

---

### Installation 🔧

````bash
git clone https://github.com/MistbornOne/fitagent.git```

```bash
cd fitagent
````

#### Setup OpenAI API Key 🔐

You need to create a new .env file:

```bash
cp .env.example .env
```

Then open the .env file and paste in your API key:

```bash
OPENAI_API_KEY=sk-...
```

**Never Share This! ❌**

If you use Git to version control, make sure you add your .env to a .gitignore file _before_ you do so.

#### Run the Fitness Agent! 🔥

```bash
./run.sh

```

---

### Alternative Install with Docker 🐳

````bash
git clone https://github.com/MistbornOne/fitagent.git```

```bash
cd fitagent
````

#### Setup OpenAI API Key 🔐

You need to create a new .env file:

```bash
cp .env.example .env
```

Then open the .env file and paste in your API key:

```bash
OPENAI_API_KEY=sk-...
```

**Never Share This! ❌**

If you use Git to version control, make sure you add your .env to a .gitignore file _before_ you do so.

#### Build Docker Image

```bash
docker build -t fitagent .
```

#### Run the Fitness Agent with Docker! 🔥

```bash
docker run -it --rm \
  --env-file .env \
  -v ~/Documents/conversations:/logs \
  fitagent

```

**What this does:**

`--env-file .env` loads your OpenAI API key

`-v ~/Documents/conversations:/logs` mounts your conversation log folder

`fitagent` is the name of the image you built (or pulled)

> 💡 Make sure the `.env` file exists in your current directory.

---

## Change AI Model 🔄

You will be prompted on first run to choose a model, which will persist until you force a change with the command below:

```bash
./run.sh --change-model
```

Or

```bash
docker run -it --rm \
-e OPENAI_API_KEY=sk... \
fitagent --change-model
```

---

### Saving Sessions 📝

When you quit a session with `q`, `quit`, or `exit`, your full conversation is saved to:

```bash
conversations/session_YYYY-MM-DD_HH-MM-SS-topic-we-discussed.md

```

This lets you review past sessions, reflect, or build a fitness journal.

---

### Example Session ✅

```bash
Fitness Agent: I'm Ted, your fitness agent.  
What can I help you with today?

Use [q] to quit

You: I want to get fit, of course!
Fitness Agent: That's fantastic! Getting fit is a rewarding journey. Let’s get started with some questions to tailor your fitness program. What are your specific fitness goals? For example, are you looking to lose weight, build muscle, improve endurance, etc.?

```

---

License 📜

MIT
