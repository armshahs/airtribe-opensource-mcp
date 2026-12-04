# Build a Remote MCP Server with Open-Source Models

In this workshop you use [OpenCode](https://opencode.ai) and a free open-source model to build an MCP server, run it on your machine, and test it in the same OpenCode terminal. OpenCode already includes free models, so you do not need an API key for this tutorial.

This repository is the starter. It does not include the server yet. OpenCode reads `prompt.json` and creates the server under `src/`.

Video tutorials: [Open in Google Drive](https://drive.google.com/drive/folders/1ish_aCpQAz_uboDvCOAuL_5wLzblrMaK?usp=sharing)

## Workshop steps

1. Clone your GitHub repository.
2. Install OpenCode.
3. (Optional) Add an API key.
4. Run the AI implementation.
5. Run the MCP server locally.
6. Reload OpenCode and confirm the MCP.
7. Ask the MCP questions in OpenCode.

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

Stay in this folder. You will start OpenCode in section 4.

## 3. API keys (optional)

This tutorial uses the free models provided inside OpenCode. You do not need a Sarvam, Groq, or NVIDIA API key.

If you want your own provider later, rename `.env.example` to `.env` and paste a key from [Sarvam](https://dashboard.sarvam.ai), [Groq](https://console.groq.com), or [NVIDIA Build](https://build.nvidia.com). Skip that for this tutorial and stay on a free OpenCode model.

## 4. Run the AI implementation

From the `airtribe-opensource-mcp` folder, start OpenCode. This command works on both Windows and Mac:

```bash
opencode
```

Inside OpenCode, run `/models` and select a free model.

Then enter:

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

OpenCode should now start building the application. Leave this session open. You will come back to it in section 6.

## 5. Run the MCP server locally

Once OpenCode has finished, you have a Node.js application in this folder. Open a second terminal and run the commands below from `airtribe-opensource-mcp`. They work on both Windows (PowerShell or Command Prompt) and Mac (Terminal).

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

## 6. Reload OpenCode and confirm the MCP

Keep the server from section 5 running. `opencode.json` already points OpenCode at `http://localhost:3000/mcp`.

Go back to the OpenCode terminal from section 4 and refresh it:

```text
/reload
```

Then list the connected MCP servers:

```text
/mcp
```

You should see the ads analytics MCP.

## 7. Ask questions in OpenCode

Stay in the same OpenCode terminal. The server from section 5 should still be running.

## Questions to ask the MCP

The dataset covers 24–30 November 2026. It has five brands — Urban Threads, Glow Cosmetics, FitFuel, HomeNest, and TechNova — on Meta, Google, and TikTok. Spend and revenue are in INR.

Paste these into the same OpenCode session from section 7. Ask them in your own words. You do not need to name the tool. OpenCode should call one.

**List the brands**

- Which brands can you look up, and which platforms does each one run on?

**Look up performance**

- How did FitFuel perform from 24 November 2026 to 30 November 2026? Include spend, revenue, and ROAS.
- What was Glow Cosmetics' spend, clicks, and CPA on Meta that week?
- How did the Urban Threads Search campaign perform?

**Compare brands**

- Which brand had the highest ROAS from 24 to 30 November 2026?
- On TikTok, which brand had the lowest CPA?
- Which brand spent the most on Google?

**Compare platforms**

- For FitFuel, which platform had the higher ROAS, Google or Meta?
- Rank Meta, Google, and TikTok for TechNova by spend.
