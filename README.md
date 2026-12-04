# Build a Remote MCP Server with Open-Source Models

In this workshop you use [OpenCode](https://opencode.ai) and hosted open-source models from Groq, NVIDIA, and Sarvam to build an MCP server, run it on your machine, expose it with ngrok, and test it in ChatGPT or the Cloudflare AI Playground.

This repository is the starter. It does not include the server yet. OpenCode reads `prompt.json` and creates the server under `src/`.

## Workshop steps

1. Clone your GitHub repository.
2. Install OpenCode.
3. Generate API keys from Groq, NVIDIA, and Sarvam.
4. Run the AI implementation.
5. Run the MCP server locally.
6. Expose the server through ngrok.
7. Test the remote MCP in ChatGPT or the Cloudflare AI Playground.

## 1. Clone your GitHub repository

1. Create a folder on your computer.
2. Open that folder in a code editor such as VS Code or Cursor. 
3. Open the terminal (Windows PowerShell, CommandPrompt, Git Bash OR Mac Terminal) and clone the repository:

```bash
git clone https://github.com/armshahs/airtribe-opensource-mcp.git
```

If you do not have Git on your laptop, skip the clone command. Open the [GitHub URL](https://github.com/armshahs/airtribe-opensource-mcp), download the ZIP file, unzip it, and place the unzipped folder inside the folder you created in step 1. GitHub names that folder `airtribe-opensource-mcp-main`. Use that name in the next step instead of `airtribe-opensource-mcp`.

4. Go into the cloned folder:

```bash
cd airtribe-opensource-mcp/
```

5. Rename `.env.example` to `.env`

## 2. Install OpenCode

Install OpenCode from the terminal. Use the CLI for this workshop so the steps stay the same for every attendee. Do not use the desktop app.

### Step 1: Install Node.js

Install the current **LTS** release from the [Node.js website](https://nodejs.org).

- **Windows:** download the Windows Installer (`.msi`) and run it.
- **Mac:** download the macOS Installer (`.pkg`) and run it.

Close the terminal and open it again, then check that Node.js and npm are available. These commands are the same on Windows and Mac:

```bash
node -v
npm -v
```

Each command should print a version number.

### Step 2: Install the OpenCode CLI

These are the current CLI install options from [OpenCode](https://opencode.ai).

**Windows (PowerShell or Command Prompt):**

```powershell
npm install -g @opencode/cli
```

**Mac (Terminal):**

```bash
curl -fsSL https://opencode.ai/v2/install | bash
```

On Mac, the script installs OpenCode and updates your PATH. Close Terminal and open it again before the next step. On Windows, do the same if `opencode` is not recognized.

### Step 3: Verify the installation

```bash
opencode --version
```

From the folder where you ran `git clone`, open the project. The folder name and command are the same on Windows and Mac:

```bash
cd airtribe-opensource-mcp
```

Stay in this folder. You will start OpenCode after the API keys are in `.env`.

## 3. Generate API keys from Groq, NVIDIA, and Sarvam

Create accounts with all three providers before the workshop if you can. You can also create them during the session.

- [Groq Console](https://console.groq.com)
- [NVIDIA Build](https://build.nvidia.com)
- [Sarvam Dashboard](https://dashboard.sarvam.ai)

The pages and the commands below are the same on Windows and Mac.

### Step 1: Generate a Groq key

1. Sign up at [Groq Console](https://console.groq.com).
2. Open **API Keys**.
3. Create a new API key.
4. Copy the key.

Groq's API is OpenAI-compatible, and OpenCode can call it as a provider.

### Step 2: Generate an NVIDIA key

1. Open [NVIDIA Build](https://build.nvidia.com).
2. Sign in.
3. Select a model from the NVIDIA NIM catalog.
4. Choose the option to get an API key.
5. Generate the key and copy it.
6. Copy the model ID shown for that model. You will paste it into `opencode.json` in step 5.

NVIDIA's hosted inference endpoint is `https://integrate.api.nvidia.com/v1`.

### Step 3: Generate a Sarvam key

1. Sign up on the [Sarvam Dashboard](https://dashboard.sarvam.ai).
2. Open **API keys**.
3. Generate an API subscription key.
4. Copy it.

This workshop uses Sarvam Token Factory's OpenAI-compatible API at `https://api.sarvam.ai/v2`.

Some model IDs you can use:

- `sarvam-105b`
- `glm5.3`
- `glm5.3-flash`
- `gemma4`

Check which models are available in the dashboard. Sarvam documents Token Factory and the OpenAI-compatible API in the [Token Factory docs](https://docs.sarvam.ai/api/token-factory).

### Step 4: Add the keys to `.env`

Open the `.env` file you created in section 1, in the repository root. Each key line is empty after the `=`. Paste your key there, with no spaces or quotes. Leave `PORT=3000`.

A Groq line starts like this:

```bash
GROQ_API_KEY=
```

After you paste a key, it looks like this. The value below is made up:

```bash
GROQ_API_KEY=gsk_example_91f3c0a7b2e84d6f
```

Do the same for NVIDIA and Sarvam:

```bash
# Groq
GROQ_API_KEY=gsk_example_91f3c0a7b2e84d6f

# NVIDIA
NVIDIA_API_KEY=nvapi-example-71ab90c4d2e64f10

# Sarvam
SARVAM_API_KEY=sk_sarvam_example_44c8e1a09b7d

PORT=3000
```

The repository already includes `.env.example` with the same names and empty values. Do not commit `.env`. It holds your keys, and `.gitignore` already excludes it.

### Step 5: Point OpenCode at all three providers

OpenCode can use Groq, NVIDIA, and Sarvam in one project. You switch models inside the session. You do not create a new project or change the server code.

`opencode.json` in the repository root is the starting configuration. It sets up all three as OpenAI-compatible providers and reads the keys from environment variables. Open that file and replace `YOUR_NVIDIA_MODEL_ID` with the model ID you copied from NVIDIA Build.

```json
{
  "$schema": "https://opencode.ai/config.json",
  "model": "groq/llama-3.3-70b-versatile",
  "providers": {
    "groq": {
      "name": "Groq",
      "env": ["GROQ_API_KEY"],
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": {
        "baseURL": "https://api.groq.com/openai/v1"
      },
      "models": {
        "llama-3.3-70b-versatile": {
          "name": "Llama 3.3 70B"
        }
      }
    },
    "nvidia": {
      "name": "NVIDIA NIM",
      "env": ["NVIDIA_API_KEY"],
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": {
        "baseURL": "https://integrate.api.nvidia.com/v1"
      },
      "models": {
        "YOUR_NVIDIA_MODEL_ID": {
          "name": "NVIDIA Selected Model"
        }
      }
    },
    "sarvam": {
      "name": "Sarvam Token Factory",
      "env": ["SARVAM_API_KEY"],
      "package": "@opencode/ai/providers/openai-compatible",
      "settings": {
        "baseURL": "https://api.sarvam.ai/v2"
      },
      "models": {
        "glm5.3": {
          "name": "Sarvam GLM 5.3"
        }
      }
    }
  }
}
```

OpenCode does not load a project `.env` file by itself. Load it when you start OpenCode.

From the project folder, install the dotenv CLI. This command is the same on Windows and Mac:

```bash
npm install -D dotenv-cli
```

Start OpenCode with the keys loaded:

```bash
npx dotenv -e .env -- opencode
```

The keys stay in `.env`. They are not written into `opencode.json`.

### Step 6: Switch between providers

Inside OpenCode, run:

```text
/models
```

You should see the models from `opencode.json`. Switch among:

- `groq/llama-3.3-70b-versatile`
- `nvidia/YOUR_NVIDIA_MODEL_ID`
- `sarvam/glm5.3`

Use manual switching for this workshop. If Groq runs out of credits or hits a rate limit, switch to NVIDIA or Sarvam with `/models`.

Do not set up automatic fallback. OpenCode's model list does not move you to another provider when credits run out. Automatic failover needs a separate gateway, such as LiteLLM, with OpenCode pointed at that gateway. That adds another component and another place the workshop can fail.

## 4. Run the AI implementation

Once the repository and API keys are configured, start OpenCode from the `airtribe-opensource-mcp` folder. This command works on both Windows and Mac:

```bash
npx dotenv -e .env -- opencode
```

If OpenCode is already open from section 3, use that session and skip to the prompt below.

Inside OpenCode, enter:

```text
Read prompt.json and execute the instructions.

Start by inspecting all existing repository files,
especially mock-data-set.json and to-do.json.

Build the complete MCP server in TypeScript.

Follow the implementation phases and update
to-do.json after every successfully completed task.

Do not stop after creating a plan. Implement,
test and fix the application.

At the end, show me the commands to run the server.
```

OpenCode should now start building the application.

If it runs out of credits, switch providers with `/models` and continue in the same repository.

## 5. Run the MCP server locally

Once OpenCode has finished, you have a Node.js application in this folder. Run the commands below from `airtribe-opensource-mcp`. They work on both Windows (PowerShell or Command Prompt) and Mac (Terminal).

### Step 1: Install dependencies

```bash
npm install
```

### Step 2: Start the server

OpenCode should have added an npm script. Start the server with:

```bash
npm run dev
```

Expected output:

```text
Ads Analytics MCP Server started

Port: 3000
Transport: Streamable HTTP
MCP Endpoint: http://localhost:3000/mcp
Health: http://localhost:3000/health
```

Leave this terminal open. The server stops when you close it.

### Step 3: Test health

Open this address in a browser on Windows or Mac:

```text
http://localhost:3000/health
```

Expected response:

```json
{
  "status": "ok",
  "service": "ads-analytics-mcp"
}
```

This confirms that the HTTP server is running. It does not yet prove that an MCP client can connect.

## 6. Expose the server through ngrok

Keep the server from section 5 running on port 3000. ngrok gives that local server a public HTTPS address.

### Step 1: Create an ngrok account

Sign up at [ngrok](https://ngrok.com) and copy your authentication token from the [dashboard](https://dashboard.ngrok.com/get-started/your-authtoken). The site is the same on Windows and Mac.

### Step 2: Install ngrok

**Windows (PowerShell):**

```powershell
winget install ngrok -s msstore
```

If that is not available, download the Windows executable from the [ngrok downloads page](https://ngrok.com/download/windows).

**Mac (Terminal):**

```bash
brew install ngrok
```

If Homebrew is not installed, download the macOS executable from the [ngrok downloads page](https://ngrok.com/download/mac-os).

### Step 3: Configure your authentication token

This command works on both Windows and Mac. Replace `YOUR_AUTH_TOKEN` with the token from the dashboard:

```bash
ngrok config add-authtoken YOUR_AUTH_TOKEN
```

### Step 4: Start the tunnel

Make sure the Node.js server is still running on port 3000. Open a second terminal. On Windows use PowerShell or Command Prompt. On Mac use Terminal. This command works on both:

```bash
ngrok http 3000
```

ngrok prints an HTTPS URL similar to:

```text
https://example-123.ngrok-free.app
```

Your MCP endpoint is that URL plus `/mcp`:

```text
https://example-123.ngrok-free.app/mcp
```

Use the hostname ngrok printed for you. `example-123` is only a sample. Leave this terminal open. The ngrok URL forwards requests to your local Node.js application.

### Step 5: Test the public endpoint

Open the health URL in a browser. This works on both Windows and Mac:

```text
https://example-123.ngrok-free.app/health
```

Then use the MCP Inspector again with:

```text
https://example-123.ngrok-free.app/mcp
```

This confirms that the MCP works through the public tunnel, not only on localhost.

## 7. Test the remote MCP

Keep the section 5 server running and the section 6 ngrok tunnel open. Your MCP URL is the HTTPS address ngrok printed, plus `/mcp`:

```text
https://example-123.ngrok-free.app/mcp
```

Open `http://localhost:4040` to confirm ngrok is receiving requests. Both options below are websites, so the steps are the same on Windows and Mac. This server does not need an auth header.

### Option 1: ChatGPT web

Use this when your ChatGPT account can add a custom MCP server. On ChatGPT web, that is available for Business, Enterprise, and Edu workspaces, and Pro accounts can connect read-only tools. You do not need Developer Mode.

1. Open [ChatGPT Plugins](https://chatgpt.com/plugins). Select **+**, then **Add custom MCP server**.
2. Name it `Ads Analytics`. Under **Connection**, paste your ngrok MCP URL. Set authentication to **No authentication**.
3. Review the warning, select **I understand and want to continue**, then **Create as a plugin**.
4. Install the plugin. Start a new chat, type `@`, and select it.
5. Send `Use the list_brands tool.` Confirm the tool call if ChatGPT asks. The reply should list the brands, and `http://localhost:4040` should show the request.

### Option 2: Cloudflare AI Playground

Use this when you cannot add a server in ChatGPT. Basic testing does not need a Cloudflare account or payment.

1. Open [playground.ai.cloudflare.com](https://playground.ai.cloudflare.com) and start a chat. Choose a model that can call tools, such as `@cf/meta/llama-3.3-70b-instruct-fp8-fast`.
2. In **Tools / MCP Servers**, paste the full ngrok MCP URL and click **Connect**. The status should turn active, and `list_brands`, `query_performance`, `compare_brands`, and `compare_platforms` should appear.
3. Send `Use the list_brands tool.` The playground should show the tool call, and `http://localhost:4040` or your server terminal should show a `tools/call` request. The reply should include the tool result.
