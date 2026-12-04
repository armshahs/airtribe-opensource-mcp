# Build a Remote MCP Server with Open-Source Models

In this workshop you use [OpenCode](https://opencode.ai) and Sarvam 105B to build an MCP server, run it on your machine, expose it with ngrok, and test it in ChatGPT or the Cloudflare AI Playground. You can also generate keys from Groq and NVIDIA and switch to those models inside OpenCode.

This repository is the starter. It does not include the server yet. OpenCode reads `prompt.json` and creates the server under `src/`.

## Workshop steps

1. Clone your GitHub repository.
2. Install OpenCode.
3. Generate a Sarvam API key.
4. Run the AI implementation.
5. Run the MCP server locally.
6. Expose the server through ngrok.
7. Test the remote MCP in ChatGPT or the Cloudflare AI Playground.

## 1. Clone your GitHub repository

### 1.1 Create a folder

Create a folder on your computer.

### 1.2 Open the folder in a code editor

Open that folder in a code editor such as VS Code or Cursor.

### 1.3 Clone the repository

Open the terminal (Windows PowerShell, CommandPrompt, Git Bash OR Mac Terminal) and clone the repository:

```bash
git clone https://github.com/armshahs/airtribe-opensource-mcp.git
```

If you do not have Git on your laptop, skip the clone command. Open the [GitHub URL](https://github.com/armshahs/airtribe-opensource-mcp), download the ZIP file, unzip it, and place the unzipped folder inside the folder you created in 1.1. GitHub names that folder `airtribe-opensource-mcp-main`. Use that name in 1.4 instead of `airtribe-opensource-mcp`.

### 1.4 Go into the cloned folder

```bash
cd airtribe-opensource-mcp/
```

### 1.5 Rename `.env.example` to `.env`

## 2. Install OpenCode

Install OpenCode from the terminal. Use the CLI for this workshop so the steps stay the same for every attendee. Do not use the desktop app.

### 2.1 Install Node.js

Install the current **LTS** release from the [Node.js website](https://nodejs.org).

- **Windows:** download the Windows Installer (`.msi`) and run it.
- **Mac:** download the macOS Installer (`.pkg`) and run it.

Close the terminal and open it again, then check that Node.js and npm are available. These commands are the same on Windows and Mac:

```bash
node -v
npm -v
```

Each command should print a version number.

### 2.2 Install the OpenCode CLI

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

### 2.3 Verify the installation

```bash
opencode --version
```

From the folder where you ran `git clone`, open the project. The folder name and command are the same on Windows and Mac:

```bash
cd airtribe-opensource-mcp
```

Stay in this folder. You will start OpenCode after the API keys are in `.env`.

## 3. Generate a Sarvam API key

This workshop runs on Sarvam 105B through [Sarvam Token Factory](https://docs.sarvam.ai/api/token-factory). Create a Sarvam account before the workshop if you can. You can also create it during the session.

- [Sarvam Dashboard](https://dashboard.sarvam.ai)

You can also generate keys from other platforms and switch to those models inside OpenCode:

- [Groq Console](https://console.groq.com)
- [NVIDIA Build](https://build.nvidia.com)

The pages and the commands below are the same on Windows and Mac.

### 3.1 Generate a Sarvam key

1. Sign up on the [Sarvam Dashboard](https://dashboard.sarvam.ai).
2. Open **API keys**.
3. Generate an API subscription key.
4. Copy it.

This workshop uses Sarvam Token Factory's OpenAI-compatible API at `https://api.sarvam.ai/v2`. OpenCode is already set to `sarvam-105b`.

Other model IDs on the same API:

- `sarvam-105b`
- `glm5.3`
- `glm5.3-flash`
- `gemma4`

Check which models are available in the dashboard. Sarvam documents Token Factory and the OpenAI-compatible API in the [Token Factory docs](https://docs.sarvam.ai/api/token-factory).

### 3.2 Add the Sarvam key to `.env`

Open the `.env` file you created in section 1, in the repository root. Each key line is empty after the `=`. Paste your key there, with no spaces or quotes. Leave `PORT=3000`.

A Sarvam line starts like this:

```bash
SARVAM_API_KEY=
```

After you paste a key, it looks like this. The value below is made up:

```bash
SARVAM_API_KEY=sk_sarvam_example_44c8e1a09b7d
```

If you also generated a Groq or NVIDIA key, paste it on its own line:

```bash
# Sarvam
SARVAM_API_KEY=sk_sarvam_example_44c8e1a09b7d

# Groq
GROQ_API_KEY=gsk_example_91f3c0a7b2e84d6f

# NVIDIA
NVIDIA_API_KEY=nvapi-example-71ab90c4d2e64f10

PORT=3000
```

The repository already includes `.env.example` with the same names and empty values. Do not commit `.env`. It holds your keys, and `.gitignore` already excludes it.

### 3.3 Generate a Groq or NVIDIA key (optional)

Skip this step if you only want Sarvam. Use it when you want another model available during the workshop.

**Groq**

1. Sign up at [Groq Console](https://console.groq.com).
2. Open **API Keys**.
3. Create a new API key.
4. Copy the key and paste it into `GROQ_API_KEY` in `.env`.

Groq's API is OpenAI-compatible. OpenCode is already set to `llama-3.3-70b-versatile`.

**NVIDIA**

1. Open [NVIDIA Build](https://build.nvidia.com).
2. Sign in.
3. Select a model from the NVIDIA NIM catalog.
4. Choose the option to get an API key.
5. Generate the key and copy it into `NVIDIA_API_KEY` in `.env`.
6. Copy the model ID shown for that model and paste it into `opencode.json`, replacing `YOUR_NVIDIA_MODEL_ID`.

NVIDIA's hosted inference endpoint is `https://integrate.api.nvidia.com/v1`.

### 3.4 Start OpenCode with the keys loaded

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

### 3.5 Switch between providers

Inside OpenCode, run:

```text
/models
```

The session starts on `sarvam/sarvam-105b`. If you added a Groq or NVIDIA key, you can switch among:

- `sarvam/sarvam-105b`
- `groq/llama-3.3-70b-versatile`
- `nvidia/YOUR_NVIDIA_MODEL_ID`

Use manual switching for this workshop. If Sarvam runs out of credits or hits a rate limit, switch to Groq or NVIDIA with `/models`.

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

### 5.1 Install dependencies

```bash
npm install
```

### 5.2 Start the server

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

### 5.3 Test health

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

### 6.1 Create an ngrok account

Sign up at [ngrok](https://ngrok.com) and copy your authentication token from the [dashboard](https://dashboard.ngrok.com/get-started/your-authtoken). The site is the same on Windows and Mac.

### 6.2 Install ngrok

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

### 6.3 Configure your authentication token

This command works on both Windows and Mac. Replace `YOUR_AUTH_TOKEN` with the token from the dashboard:

```bash
ngrok config add-authtoken YOUR_AUTH_TOKEN
```

### 6.4 Start the tunnel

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

### 6.5 Test the public endpoint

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

### 7.1 ChatGPT web

Use this when your ChatGPT account can add a custom MCP server. On ChatGPT web, that is available for Business, Enterprise, and Edu workspaces, and Pro accounts can connect read-only tools. You do not need Developer Mode.

1. Open [ChatGPT Plugins](https://chatgpt.com/plugins). Select **+**, then **Add custom MCP server**.
2. Name it `Ads Analytics`. Under **Connection**, paste your ngrok MCP URL. Set authentication to **No authentication**.
3. Review the warning, select **I understand and want to continue**, then **Create as a plugin**.
4. Install the plugin. Start a new chat, type `@`, and select it.
5. Send `Use the list_brands tool.` Confirm the tool call if ChatGPT asks. The reply should list the brands, and `http://localhost:4040` should show the request.

### 7.2 Cloudflare AI Playground

Use this when you cannot add a server in ChatGPT. Basic testing does not need a Cloudflare account or payment.

1. Open [playground.ai.cloudflare.com](https://playground.ai.cloudflare.com) and start a chat. Choose a model that can call tools, such as `@cf/meta/llama-3.3-70b-instruct-fp8-fast`.
2. In **Tools / MCP Servers**, paste the full ngrok MCP URL and click **Connect**. The status should turn active, and `list_brands`, `query_performance`, `compare_brands`, and `compare_platforms` should appear.
3. Send `Use the list_brands tool.` The playground should show the tool call, and `http://localhost:4040` or your server terminal should show a `tools/call` request. The reply should include the tool result.
