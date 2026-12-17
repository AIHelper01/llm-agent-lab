<!-- derived-from: 04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/Codex%E5%AE%9E%E8%B7%B5.md -->

# Set up Codex

[English course](../../README.md) · [Chinese lesson](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/Codex%E5%AE%9E%E8%B7%B5.md)

Start in a practice folder. Ask Codex to explain a file, then request a small edit. Check which files changed.

**Discuss**  Did the change match the original request?

---

This paper describes the installation of Codex and the way to edit the configuration file access model either by CC Switch or directly.

## I. ENHANCEMENT OF CODEX

### Mode I: Official network download (recommended)

Direct access network download installation:https://openai.com/codex/

![image-20260922084557414](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/assets/image-20260922084557414.png)





### Mode 2: Installed through Microsoft Store Installer Package

Microsoft stores in the China District cannot search Codex directly. They can use third-party shops to parse the installation packages:

1. Open Microsoft Store, find ChatGPT, copy the link.

   ![image-20260922084959618](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/assets/image-20260922084959618.png)

2. Can not open messagehttps://store.rg-adguard.net/

3. Paste the application link in the input box, select Retail:
   `https://apps.microsoft.com/detail/9PLM9XGG6VKS?hl=neutral&gl=CN&ocid=pdpshare`

4. Found in Parsing `OpenAI.Codex_26.915.4065.0_x64__2p2nqsd0c76g0.msix`(A version number will change with the update, check the publisher and x 64 architecture);

   ![image-20260922085222778](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/assets/image-20260922085222778.png)

5. Double-click the installation after download.

> This method is analysed by third parties on the website and priority is given to official installation channels.

## II. COdex Official package note

The following screenshot is available for display in the classroom. [Cordex Official Page](https://openai.com/codex/)Yes.



![image-20260922090241426](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/assets/image-20260922090241426.png)

![image-20260922090256635](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/assets/image-20260922090256635.png)

## iii. Through CC Switch Access Model

### 3.1 CC Switch What is it?

CC Switch is an open-source, cross-platform desktop tool that can be used to manage model provider configurations for tools such as Codex and switch to third party API.

The next step is to demonstrate third-party platform access with DeepSeek, followed by local model access for the course.

![img](https://www.runoob.com/wp-content/uploads/2026/05/418bd00f-3279-4bab-9c73-e7c2d98c96cf.webp)

------

### 3.2 Modus operandi

When the route is enabled, CC Switch can forward Codex's request on this machine, send it to the selected model service, and return the response to Codex.

It also manages the local configuration of Codex. The specific request path depends on the route and provider settings.

![img](https://www.runoob.com/wp-content/uploads/2026/05/055cf8d5-916f-44fb-ae24-75076126f1f7.webp)

### 3.3 Pre-condition

Before starting the configuration, make sure that you have met the following conditions:

| Conditions             | Annotations                                                         |
| :--------------- | :----------------------------------------------------------- |
| Codex Installed     | It's through. https://openai.com/codex/ Download installation                      |
| DeepSeek API Key | Go to [platform.deepseek.com](https://platform.deepseek.com/) Register and Access |
| Operating systems         | Windows 10+, MacOS 12+ or mainstream Linux distribution                   |

------

### 3.4 Installation of CC Switch

Download mode I: access [CC Switch website](https://ccswitch.io/zh/)Downloads the installation package.

![image-20260922090657962](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/assets/image-20260922090657962.png)

Download mode II: access [GitHub Releases](https://github.com/farion1231/cc-switch/releases/latest), select the installation package for the corresponding platform.

![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1780134280417.png)

Select the corresponding installation according to your operating system.

### macOS

The MacOS version has been notarized and can be installed directly with Homebrew:

```
# Install CC Switch (notarized version) with Homebrew
brew install --cask cc-switch
```

### Windows

From [GitHub Releases](https://github.com/farion1231/cc-switch/releases/latest) Download **.msi** Install the package, double-click run it.

### Linux(Ubuntu/Debian)

```
# Install CC Switch Deb Package
sudo dpkg -i CC-Switch-*.deb
```

Commencing CC Switch after installation, the main interface will appear on the desktop or system tray.

![img](https://www.runoob.com/wp-content/uploads/2026/05/runooob_1780134395945.png)

> More about CC Switch:https://www.runoob.com/ai-agent/cc-switch.html

------

### 3.5 Add DeepSeek Providers (example)

Add DeepSeek to CC Switch as an API provider so that Codex requests can be forwarded to DeepSeek.

The operational steps are as follows:

1. Opens CC Switch, and applies the switchbar to the top to select Codex.

2. Click on the left "Providers" area + Add Projecter.

   ![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1780134563766.png)

3. Search in preset list **DeepSeek**, select the appropriate preset. The preset name and the available model are based on the current version.

   ![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1780134647106.png)

4. Fill yourself in the form. **DeepSeek API Key**, and check the remaining fields.

   ![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1780134745759.png)

5. Starts the local route map, then click to save.

   ![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1780134853096.png)

#### Open route

Switch to DeepSeek, the system will show us how to open the path. We can click the settings button in the upper left corner to access the settings page:

![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1780135076546.png)

Click on the route settings menu to open the route:

![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1780135200979.png)

And then choose Codex:

![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1780135291353.png)

Reopen Codex, check model signs and send test messages to confirm access success:

![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1780135600859.png)





### 3.6 Add local models (using this course)

Add a local model provider for Codex in CC Switch, fill out the model ID, API address and assurance information used in the course, and switch to the provider after saving.

![image-20260922093337800](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/assets/image-20260922093337800.png)



CC Switch manages the Cordex user-level profile `C:\Users\<username>\.codex\config.toml`. You can open the file to check the provider 's configuration and set the route by the interface hint.



![image-20260922093527758](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/assets/image-20260922093527758.png)



![image-20260922092306772](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/assets/image-20260922092306772.png)

![image-20260922092341407](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/assets/image-20260922092341407.png)



**Authentication:** Restart Codex to send a test message to confirm that the local model is able to respond properly.

![image-20260922092557172](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/assets/image-20260922092557172.png)

---

If you do not use CC Switch, you can also manually modify the configuration file.

## IV. Direct Configuration of Local Models (vLM)

> Presumed: vLLM service has been started, this example is `http://127.0.0.1:8000/v1`, and the service side supports the Reponses API used by Codex. Only the Chat Rules interface is available, the configuration below cannot be used directly.

### 4.1 Set the API Key environment variable

Open PowerShell Execute`setx` For permanent writing, the terminal needs to be reopened for effective:

```powershell
setx VLLM_API_KEY "YOUR_API_KEY"
```

**Reopen** PowerShell later verify:

```powershell
echo $env:VLLM_API_KEY
```

### 4.2 Modify Codex Profile

Edit User Level Configuration `C:\Users\<username>\.codex\config.toml`. Amend the original entry to avoid double definition if the same name or provider is configured:

```toml
model_provider = "vllm"
model = "my_qwen3.5_122b"
disable_response_storage = true
model_reasoning_effort = "medium"

[model_providers.vllm]
name = "vLLM"
env_key = "VLLM_API_KEY"                    # Note: The [name] of the environment variable is not a Key value
base_url = "http://127.0.0.1:8000/v1"
wire_api = "responses"
requires_openai_auth = false
```

**Configuration elements:**

- `env_key` Fill in the environment variable**Name** `VLLM_API_KEY`, not the key contents.
- If you are a user of environmental variables, then you should be able to use them.`requires_openai_auth` Should read `false`;as `true` It will make Codex ignore `env_key`.
- Modifys the configuration to restart Codex and sends a test message to verify the connection. If CC Switch is used at the same time, check if it overwhelms the manual configuration.

---

> **Image description:** Some of the pictures in the text refer to the author's computer. `C:\...` path, which may not be displayed when copying to another computer. Before distributing educational material, it is recommended that the picture be placed next to the document `assets/` The directory and the relative path. The screenshot of the external website and the CC Switch interface may change with the version.





## V. INTERVIEW STRUCTURE

After installation is completed, the following steps are taken:

1. Open Codex App

2. The following interfaces after successful login are available:

Codex App consists mainly of the following regions:

| Regional           | Functions                         |
| :------------- | :--------------------------- |
| **Project Sidebar** | Manage multiple projects, quickly switch       |
| **Item List**   | Show all sessions to support filtering and archiving |
| **Review Panel**   | View file changes made by Codex    |
| **Terminal Panel**   | Independent built-in terminals for each project       |
| **Skills Selector** | Browse and enable custom skills         |

![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1788486335266.png)

On the left is the Workstream Navigation Area, with the Agent Dialogue and Mission Implementation Area in the middle.

Left menu description:

| Left Menu     | Annotations                                                         |
| :----------- | :----------------------------------------------------------- |
| New Dialogue       | Creates a whole new AI workspace, restarts the task.                   |
| Search         | The historical dialogue, the project records and the context are quickly searched.                     |
| Plugin         | Added external capabilities to Codex, GitHub, Gmail, etc.              |
| Autonomy       | Let Codex carry out his task automatically by time or by rules.                          |
| Item         | Ties a local folder or code repository to enable Codex to understand and operate the project.          |
| General dialogue     | A simple chat mode without binding items is suitable for day-to-day questions and content generation.             |
| History Project Thread | View tasks and chat records performed before a project.                   |
| Settings         | Configure system functions such as privileges, models, appearance, Git, MCP, browsers and computer manipulation. |

Click the icon in the top right corner of the chart below to show the multifunctional area on the right:

![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1778244589278.png)

### Search

Search for historical conversations, project records and context:

![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1778496091892.png)

### Plugins (Plugins)

The plugin can be understood as: installation of a capacity package for Codex.

Light the left.**Plugin**And you're going to go into Cordex's Capacity Extension Center.

![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1778245071259.png)

With different plugins, Codex can complete different types of work.

Common plugins:

| Plugin                     | Role                           |
| :----------------------- | :----------------------------- |
| Browser Use              | Operate browsers, open web pages, search content |
| Computer Use (computer usage) | Operate software and interfaces on Mac        |
| Spreadsheets             | Processing Excel and Table Data          |
| Presentations            | Production of PPT and presentations            |
| GitHub                   | Read and collaborate GitHub project         |
| Gmail                    | Read and sort mail                 |
| Google Drive             | Access cloud files                   |
| Slack                    | Teamwork and Message Processing             |

### Automation

Automation can be understood as giving Codex time to help you with your mission.

Light the left.**Autonomy**, you'll go to Cordex's page.

![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1778245195646.png)

You can set up:

- Time to execute
- Implementation per day
- Weekly
- Time cycle execution

What can automation do?

| scene         | Example:                         |
| :----------- | :--------------------------- |
| Project tracking     | Automatically sort items every day         |
| Warehouse inspection     | Weekly inspection of GitHub warehouse problems     |
| Continue the mission on time. | Continue the current line in half an hour.         |
| Content Monitoring     | Check web pages, mailboxes, tasklists regularly |
| Autoreporting     | Automatically generate daily newspapers, weekly newspapers, double-checks     |

### Right Multifunctional Area

The area on the right of Codex can be understood as: AI's show of results.

This is mainly used to view:

- What did Codex do?
- Changed what?
- What's the source?
- What's the outcome of the mission?

![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1778245452391.png)

Common function in right area:

| Functions            | Role                                 |
| :-------------- | :----------------------------------- |
| File Preview        | View generated files, Markdown, documents, etc. |
| Page Preview        | Direct preview of web page or front page effects           |
| Picture Preview        | View generated pictures and screenshots                 |
| PDF / Document Preview  | View PDF, PPT, Word, etc.           |
| Browner Panel    | Enable Codex to operate a web page in an inline browser      |
| Git Diff        | View differences before and after code changes               |
| Source | View the page or reference source used by AI         |
| Review  | Check and confirm AI changes                 |

Git Diff is one of our most commonly developed functions, and it shows:

- Which codes have been added
- Which codes were deleted?
- Which files have been modified

Codex can open the browser directly to the right:

- Access to the web page
- Test front page
- Screenshot
- Check UI
- Operate a website

And even:

- Click on page elements
- Tag Interface Problem
- Modify the web page from the screenshot UI



Summary list:

| Regional                 | Location                                                         | Functional description                                                     |
| :------------------- | :----------------------------------------------------------- | :----------------------------------------------------------- |
| Navigation button             | Top left corner back/forward arrows![img](https://www.runoob.com/wp-content/uploads/2026/04/runoob_1778467570130.png) | is used to switch between historical sessions or pages, similar to the way the browser moves backwards.         |
| New Dialogue               | Top of the left menu                                                 | Quick-start an ad hoc AI dialogue, which does not enter the context of a specific project and is suitable for such light tasks as direct questions, code explanations, command generation, etc. |
| Search                 | Left Menu                                                     | Searches for historical conversations, project content, files, or task records. A large project is very important, and is a global search portal for AI IDE. |
| Plugin                 | Left Menu                                                     | Management and call-up of plugin capabilities such as GitHub, terminals, databases, file systems, browser tools, etc. |
| Autonomy               | Left Menu                                                     | Create automatic missions, such as regular production of daily newspapers, periodic inspection of warehouses, automatic execution of scripts, alerting missions, etc. |
| Projects     | Central left.                                                     | The project area is managed. Each project is usually bound by a code warehouse, catalogue or workspace. |
| New project          | Left Project Area                                                 | Creates a new item. When created, you usually relate to a local folder, Git repository or remote code environment. |
| Dialogue (Charts)        | Bottom left                                                     | A global chat log area to manage non-project sessions.                     |
| Filter button             | Dialog bar right funnel icon![img](https://www.runoob.com/wp-content/uploads/2026/04/runoob_1778467721997.png) | The chat records are filtered, e.g. by item, time, type.             |
| New Chat Button         | Edit icon on the right of the dialogue bar                                           | Creates a new independent chat item.                                   |
| Main Workspace             | Central Black Area                                                 | Codex's core interactive area. This includes AI dialogue, code generation, Agent execution, document modification presentation, etc. |
| "What do we do?"     | Central Main Area                                                   | Welcome to the interface tip to guide the user to start the job.                           |
| Input Box               | Large Bottom Central Input Box                                             | Enter natural language commands for Codex, e.g., code generation, bug restoration, analysis items, restructuring, etc. |
| **@** Plugin Tips       | Enter boxtip text                                               | Support for adoption `@` Call plugins or tools, e.g. `@terminal`, `@github`, `@browser` Wait. |
| Document reference function         | Enter boxtip text                                               | You can drag or quote files directly, and allow AI to analyse specific codes.         |
| "+"button              | Bottom Left of Input Box                                                   | Adds attachments, files, pictures or additional context.                           |
| Default Permissions             | Enter the left side of the bottom of the box                                               | Controls the enforcement powers of AI Agent, e.g. read-only, allows editing of documents, allows execution of orders, etc. |
| Model Selector (in 5.5) | Bottom-Right Input Box                                                   | The model version currently in use is used to switch the area.     |
| Microphone button           | Bottom-Right Input Box                                                   | Voice input function.                                               |
| Send button             | Enter a round arrow to the right of the frame                                         | Submits the current task to Codex.                                       |
| "Access to project work"       | Enter the bottom of the box                                                   | Enter the real project Agent mode. AI understands the context based on the entire code repository, not just chat. |
| Earth Icon             | Top Right                                                       | Network or remote connection-related functions, which may be used in online mode, synchronization or remote environments.   |
| Top right sidebar button       | Top Right Rectangle Icon                                               | Controls the display of right-hand attachments such as logs, terminals, file tree, Agent state, etc. |



## VI. Initial use

We just used to focus on dialogue and projects first, and we talked about it like the regular ChatGPT page.

The project (Project) can be understood as a combination of ChatGPT chats + IDE project catalogue + AI Agent's long-term memory.

The Project binds a folder on your computer, and Codex only works in this directory.

![img](https://www.runoob.com/wp-content/uploads/2026/04/runoob_1778468093365.png)

I choose here. "Add New Item", add the codex-runoob-test:

![img](https://www.runoob.com/wp-content/uploads/2026/04/runoob_1778468489911-1.png)



Enter, and the name of the project can be found on both the left and the right sides, and multiple items can be selected in the list:



![img](https://www.runoob.com/wp-content/uploads/2026/04/runoob_1778466677962.png)

3. Send the first Prompt to start

![img](https://www.runoob.com/wp-content/uploads/2026/04/runoob_1778466722098.png)

------
