<!-- derived-from: 04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/Codex%E9%87%8D%E8%A6%81%E9%85%8D%E7%BD%AE%E8%AF%B4%E6%98%8E.md -->

# Choose permissions for Codex

[English course](../../README.md) · [Chinese lesson](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/08_Codex/Codex%E9%87%8D%E8%A6%81%E9%85%8D%E7%BD%AE%E8%AF%B4%E6%98%8E.md)

List the files the task needs to read and the ones it needs to change. Review the current settings before trying a task that writes files.

**Discuss**  Does a request to explain a file need write access?

---

Codex App can set three permission modes:

| Permission Mode     | What can I do?                        | Will I ask you?       | It suits the scene.            |
| :----------- | :------------------------------ | :----------------- | :------------------ |
| Default Permissions     | Can read and write current items, execute basic commands  | Ask if you are in danger. | Daily development (recommended)    |
| Automatically review     | AI Automatically assess risk, low risk direct execution | I'm asking for high-risk questions.       | Increased efficiency            |
| Full access rights | It's almost equal to giving Codex control of the computer.  | I don't ask.           | Advanced User / Segregation |

![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1778496459942.png)

The three powers of Codex App are essentially to control:

> How much can AI do on your computer and whether you need to be asked first?

------

## 1. Default permissions (recommended to ordinary users)

This is the safest and most balanced model.

Codex can:

- Read Project Code
- Modify the current working directory file
- Execute test commands
- Partially dependent on installation

But these are usually the first things to ask you:

- Access to external files of the project directory
- Remove a large number of files
- Network Request
- System Level Command
- High-risk shell operation

You can understand that:

> "AI is an intern. I have a lot to ask you before I go to work."

Suitable for:

- Daily writing code
- Learning projects
- Normal Frontend Development
- User not familiar with AI Agent

------

## 2. Automatic review (efficiency model)

This is the preferred model of many people now.

Core logic:

> AI first makes its own determination of risk.

For example:

### Low-risk operations

Direct implementation:

- Modify several code files
- Run, Lint.
- npm test
- Formatting Codes
- Small Reassembly

### High-risk operations

I'll still ask you:

- rm Delete
- System Directory Operations
- Network access
- Database Changes
- Large-scale document changes

So it's a lot less than the default window.

You can understand that:

> There's an automatic examiner next to AI.

Suitable for:

- HF development
- A lot of changes
- Long Age Workstream
- I don't want to keep it up."Allow"

------

## 3. Full access (hazardous mode)

This pattern is strongest.

Codex Basic Access:

- Full file system access
- Network access
- Arbitrary command execution
- Cross-Direct Operations
- No more frequent inquiries

Theoretically, it can even:

- Delete File
- Modify System Configuration
- git push
- ssh
- Operate Database
- Call External API

Essentially close:

```
sudo + Autonomy Agent
```

Many high-level users do use it for a long time.

But the risks are real:

Someone has already:

- Error Directory
- Empty Disk
- PowerShell command error
- By error script

Someone even lost 1.5 TB data.

So this model is more appropriate:

- Docker
- Virtual machine
- Temporary environment
- CI/CD
- Sandbox developer

Not quite suitable:

- Main Work Computer
- Machines with vital data

------

## Summary of the sentence

| Mode         | Similarity                 |
| :----------- | :------------------- |
| Default Permissions     | AI Internship            |
| Automatically review     | AI Engineer + Automatic Wind Control |
| Full access rights | Give AI sudo permissions      |

------

## Practical recommendations

General developer:

```
Default permissions or automatic review
```

Enough already.

Only:

- Large-scale automation
- Multi-store connection.
- Long time, autonomous addition
- Local Sandbox Environment

, then it is recommended that full access be opened.

Many old users are now used to:

```
Review normally automatically ( Auto Review )
Temporary and complete access if required (Previously) Full Access )
I'll cut it back when I'm done.
```

This is the most reasonable current stream of work.



# Codex Tilt / Command

Slash rods in Codex **/** It is a fast-track command system (Slash Commands).

Once we have entered the symbol in the dialogue box, the system will pop up the command panel, listing all available commands and their description.

Use MCP, Skills, Browser, etc. to just enter / and then select the corresponding function.

![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1778497354295.png)

You can enter if you want to raise a pet. **/Pups**, English version input **/pet**:

![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1778498123092.png)

If the Chinese twist is used, you can set the language to English:

![img](https://www.runoob.com/wp-content/uploads/2026/05/runoob_1778499288849.png)

## Command Classification

By function, four main categories can be grouped: context management, code and development workflow, model and reasoning control, personalization and others.

### Context management

Controls the command group of the dialogue thread and context window.

| Command            | Functions       | Annotations                                                         | Apply scene                     |
| :-------------- | :--------- | :----------------------------------------------------------- | :--------------------------- |
| /compact, / Compress | Compact Context | Intelligent summary of the current dialogue history, key messages maintained, token space released    | Long conversations are coming up."The context is full"Warning |
| /status, /state  | View Status   | Output key operational parameters such as current dialogue ID, consumed context token number, residual amount | Whether to execute token before operation  |

> /compact does not lose key context, it is smart to keep important code clips and decision-making information and only compress redundant dialogue rounds.

### Code and development workflow

A core function command group for developers.

| Command               | Functions     | Annotations                                                         | Apply scene                           |
| :----------------- | :------- | :----------------------------------------------------------- | :--------------------------------- |
| /review, /code review | Code Review | Allow Claude to conduct a systematic review of current files or assigned code segments to check potential bugs, security issues, performance bottlenecks and code styles | Submit PR before, after re-constructing             |
| /side, /side       | Side dialogue | Initiation of an independent dialogue in a temporary branch, without prejudice to the main line, which may be merged, abandoned or retained upon completion | You want to try something fast, but don't contaminate the history of the main conversation. |
| /fork, /associated       | Derivative branch | Split dialogue into local Git branches or new work tree to support parallel exploration of different options  | When comparing scheme A with scenario B         |
| /mcp               | MCP Status | Lists all MCP (Model subject Protocol) servers connected to the current dialogue, and looks at the online status and list of available tools | Check connectivity when external tools do not respond       |

> The difference between /side and /fork: /side is a branch of the dialogue level that is suitable for rapid testing; /fork will create the Git branch, suitable for parallel development at the code level.

### Models and reasoning controls

Command group to adjust AI capabilities and depth of thinking.

| Command                  | Functions     | Annotations                                                     | Apply scene                                           |
| :-------------------- | :------- | :------------------------------------------------------- | :------------------------------------------------- |
| /Reasoning, /Judgery mode | Intensity of reasoning | Switch between low/ medium / upper 3-serial reasoning strength, display the current slot in real time after command | Complex algorithms are up and down, and routine questions and answers are kept low.                   |
| /Model, / Model         | Model Switch | Switch between different AI models and display the current model name after the command               | Quick generation of sample code lightweight model, depth structure analysis of flagship model |

> High-intensity reasoning responds slower but more accurately, and lower-intensity responses are faster. Switch to high-intensity reasoning when debugging complex bugs.

### Personalization and other

Experience customisation and auxiliary function command groups.

| Command             | Functions     | Annotations                                                         | Apply scene                   |
| :--------------- | :------- | :----------------------------------------------------------- | :------------------------- |
| /persona, /personal  | Set Personality | Adjust Claude 's response tone and style, e. g."It's simple and straightforward.", "Detailed teaching"or"Senior Engineer"Wait for presets | Unify output styles for teamwork     |
| /feedback, /results | Submission of feedback | Fast-track feedback channels, report bugs, make functional recommendations or share experience       | Immediate feedback when output quality problems are encountered |
| /pet, / pet      | Desktop pets | Switch desktop pet display status, a small egg function, built in Claude Code      | When you need to focus, call it out. |

------

## Recommended Workstream

The integration of slash commands into the day-to-day development process can be more than productive.

```
# Step 1: Check the context balance before starting a new assignment
/status

# Step 2: Complex problems and increased reasoning
/reasoning   # Switch to"High"Trail

# Step 3: Once code changes have been completed, start the review
/review

# Step 4: Explore uncertain options and open side dialogue
/side

# Step 5: Concrete history when context is close to full
/compact
```

| Steps | Timing         | Recommended command       | Purpose                                       |
| :--- | :----------- | :------------- | :----------------------------------------- |
| 1    | Before starting a new task | /status        | Confirm the amount and amount of the context and determine whether a new dialogue is needed |
| 2    | Problems encountered | /reasoning     | Increased reasoning to obtain more in-depth analysis             |
| 3    | Before submitting PR   | /review        | Capture border conditions and potential bugs that may be missed           |
| 4    | Explore new options   | /side or /fork | Testing in a secure environment without compromising the progress of the main line           |
| 5    | When the context is full | /compact       | Constrict the historical dialogue and keep key context               |

------

## Quick Reference

The summary table below summarizes the summary information of all the 11-enclosed commands.

| Command       | Functions       | Synopsis Notes                                 |
| :--------- | :--------- | :--------------------------------------- |
| /compact   | Compact Context | A long conversation token short, smart summary history    |
| /status    | View Status   | Dialogue ID, token usage, balance overview        |
| /review    | Code Review   | AI autocheck bug, security, performance, style        |
| /side      | Side dialogue   | Safe exploration in temporary branches, without polluting the main line.           |
| /fork      | Derivative branch   | Create Git branch or new task tree, evolve in parallel        |
| /mcp       | MCP Status   | View external service connections and tool availability           |
| /reasoning | Intensity of reasoning   | Low / Medium / High 3 & High, display the current slot after command |
| /model     | Switch Model   | Toggle the bottom AI model, display the current model name after the command   |
| /persona   | Set Personality   | Adjust AI response tone and style                   |
| /feedback  | Submission of feedback   | Reporting problems or recommendations to Anthropic              |
| /pet       | Desktop pets   | Wake up or close inner desktop pets (Egg function)       |

# Codex Computer Use

The Computer Use (computer manipulation) is a function provided by Codex that allows Codex to view and operate the GUI on MacOS or Windows.

This feature is used to perform desktop application operations, browser interaction, application set-up adjustments, etc. when command line tools or structured integration do not meet demand.

Computer Use (computer manipulation) gives Codex the ability to "see" and "operate" desktop applications, which, unlike command line tools, directly interact with graphical interfaces, including clicking buttons, entering text, browsing menus, etc.

The Computer Use (computer manipulation) function applies to scenes that require visual validation or graphical interface interaction, such as testing desktop applications, replicating bugs that appear only in GUI, or operating data sources that do not provide plugins.

> It is recommended that it be used only for missions of clear scope and that a reminder of authority be observed during implementation.

------

## Environment Settings

The necessary plugin installation and permission configuration needs to be completed before using Computer Use.

### Install Computer Use plugin

Open Codex Settings, found **Computer Use** options, click **Install** Installs a Computer Use plugin.

Once installed, Codex can start operating the desktop application.

![img](https://www.runoob.com/wp-content/uploads/2026/06/cs_1781008475673.png)

### MacOS Permission Configuration

On MacOS, the following two system privileges are required:

| Permissions                             | Use                                      |
| :------------------------------- | :---------------------------------------- |
| **Screen Recording** | Allow Codex to view the interface content of the target application         |
| **Accessibility**    | Allow Codex to perform interactive operations such as clicking, input, navigation etc. |

The system will pop up a permission request on first use, and just do the prompt authorization.

### Windows Usage Notes

On Windows, Computer Use needs to run on the active desktop.

During a mission, the target application must remain visible on the current active desktop, and Codex will take over the mouse pointer and keyboard input.

> On Windows, Computer Use cannot run backstage. If you need to continue using desktops at the same time, it is recommended to use virtual machines or a second device.

Next thing we do, just let it open a web site in the dialogue window, and it's gonna use the Computer Use:

![img](https://www.runoob.com/wp-content/uploads/2026/06/cs_1781008617639.png)

------

## Use scene

When the task depends on a graphical user interface and it is difficult to verify it only by a file or by a command line output, select Computer Use.

### scene suitable for using Computer Use

| scene           | Annotations                                                         |
| :------------- | :----------------------------------------------------------- |
| Desktop Application Test   | Test the MacOS application, Windows application, iOS emulator process or other desktop application that Codex is building |
| Browser Operations     | Execute tasks that need to be done through the Web Browser                            |
| Bug Revert       | Revert bug only appearing in graphical interface                                 |
| Apply Settings Adjustments   | Modify application settings that need to be completed by UI click                       |
| Non-plugin data sources   | View or operate without application of plugins or information from data sources                 |
| MacOS Backstage Tasks | Run a limited back-office task on the MacOS while continuing to work elsewhere    |
| Cross-application workflows   | Implement automated processes involving multiple applications                                 |

> For locally constructed Web applications, preference is given to the Codex built-in browser (in-appbrowser) instead of the Computer Use.

### Windows Front Desk

On Windows, task Use runs on the current active desktop.

It cannot run backstage, so during the performance of the task, Codex moves the mouse pointer, enters text and takes over the front desk operation.

If it is necessary for Windows missions to continue on your departure, there are two options:

- Keep Windows devices unlocked and connected to the Internet, viewing progress or sending subsequent instructions via remote control of mobile phones.
- Run Codex on Windows Virtual Machine, so Computer Use takes over the Virtual Machine, not your master desktop.

------

## Start a Computer Use job

Reference in hints **@Computer** or **@AppName**, or directly let Codex use the Command Use.

Specific applications, windows or processes that Codex should operate need to be clearly described.

![img](https://www.runoob.com/wp-content/uploads/2026/06/cs_1781008777336.png)

You can enter the following calls in the input box:

```
Use Computer Use Open application, repeat login process bug,♪ And repair the cause of the ♪ bug is the simplest code path.
Rerun the same after each change UI Process validation.
```

Use in input box **@Chrome** Call browser browser:

![img](https://www.runoob.com/wp-content/uploads/2026/06/cs_1781008810452.png)

For example:

```
Open @Chrome Checks whether the closing pages of the latest changes are still working.
```

> If the target application provides a dedicated plugin or MCP server, use these structured integrations for data access and repeatable operations.

------

## Competence and approval

The system permissions for Computer Use are separated from the application approvals for Codex.

On macOS, screen recording and assistive functionality allows Codex to view and operate applications.

The application approval determines which applications you allow Codex to use.

The file reading, file editing and shell commands still follow the lined sandbox and approval settings.

### Apply permissions management

When using Computer Use, Codex can only view and operate the applications you allow.

In the course of the mission, Codex will ask for your permission before using an application.

You have a choice. **Always allow**, so that Codex does not have to ask again when it is used.

Available in Codex **Computer Use** , remove the application from the " always allowed " list.

### Sensitive Operations Approval

Codex may request additional permission for sensitive or destructive operations.

### Dismantling.

If Codex is unable to view or control an application, follow the following steps:

- On MacOS, open **System Settings > Privacy and Security**Check if the "screen recording" and "support" rights for Codex are on.
- On Windows, ensure that the target is visible in the active desktop session.

------

## Lock in (macOS)

Locked Use is a macOS feature.

It allows Codex to continue to use Computer Use after your Mac lock screen, but needs to be manually activated.

Applies scene: Codex missions are launched from connected devices, and the task requires desktop application, but Mac is locked.

### The rationale.

When locking is enabled, Codex installs an Apple authorized plugin (authorization plug-in) to participate in the macOS unlocking process.

The design scope for locking in is very limited: it is not a universal remote unlocking path, nor does it allow other applications or local processes to unlock computers.

### Enable step

1. Open **Codex Settings > Computer Use**.
2. Enable "Locked Computer Use"
3. Starts a task using Computer Use (after the Mac screen lock) from the connected device.

### Security mechanisms

When the Codex mission accesses the application through the Computer Use after the Mac lock screen, Codex will temporarily unlock the Mac while preventing local use and retaining lock protection.

Before unlocking, Codex will verify whether the unlocking request belongs to an active and trusted Computer Use round.

Outside this short authorized window, Codex will refuse to unlock and will alert you to unlocking it manually.

### Lock security for use

| Protection measures            | Annotations                                                         |
| :------------------ | :----------------------------------------------------------- |
| Short time-limited authorization window      | The authorized window is valid only for the current attempt to unlock and lasts for a short period                 |
| Codex only automatically unlocks the lock | Automatically unlocks the Codex available only for active Computer Use rounds          |
| Overwrite all monitors      | During the temporary unlocking of the desktop, Codex will overwhelm all monitors                 |
| Local Input Test        | If local keyboard or pointer input is detected, Codex will immediately relock Mac and suspend the automatic unlock until you do it manually. |

------

## Safety guidelines

When using Computer Use, Codex can view screen contents, intercept screenshots, and interact with the window, menu, keyboard input and clipboard status in the target application.

Visible applications, browser pages, screenshots and open files in target applications may be processed by Codex as context during the performance of the task.

### Safety Operations Recommendations

| Recommendations                  | Annotations                                                         |
| :-------------------- | :----------------------------------------------------------- |
| One goal at a time.          | Only one clear target application or process is given to Codex each time                      |
| Anytime.            | You can stop the mission or take control of the computer at any time.                         |
| Close Unnecessary Sensitive Applications  | Keep sensitive applications closed unless the mission requires them                   |
| Watch out for Windows front desk. | On Windows, Codex will take over the front desk input; it is recommended to use the second device, virtual machine, or to stop the task before using the desktop in person |
| Avoid key-related tasks    | Avoid a key job unless you are present and can authorize every step of the operation     |
| Review the application privileges hint      | Look carefully at the right hint before allowing Codex to use an application              |
| Use "Always permitted" carefully.  | Only trust you in Cordex's application option "Always allowed" for future assignments.  |
| Critical settings need to be present.        | Make sure to be present to monitor account, security, privacy, network, payment or voucher-related settings |
| Watch the window switch          | Cancel task immediately if Codex starts interacting with the wrong window                |

### Browser Use Care

If Codex uses your browser, it can interact with the page you have already posted.

Please review website behaviour as you do yourself: the web page may contain malicious or misleading content, while the website may consider approved hits, forms submitted and log-in operations to be from your account.

If you need to continue using the browser while working on the Codex, you can use another different browser.

### Functional limits

Computer Use cannot automate terminal applications or Codex itself because automation may bypass Codex security strategies.

It is also unable to identify as an administrator or to approve security and privacy access tips on computers.

### Data description

The file editing and shell commands still follow Codex approvals and sandbox settings.

Changes made through desktop applications may not appear in the review panel before they are saved to disks and tracked by the project.

Your ChatGPT data control settings apply to content processed through Codex, including screenshots intercepted by Computer Use.