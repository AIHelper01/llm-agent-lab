<!-- derived-from: 04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-Dify/02_Dify%E6%9E%84%E5%BB%BA%E6%99%BA%E8%83%BD%E4%BD%93%E4%B8%80%E9%A1%B5%E7%BA%B8%E9%80%9F%E9%80%9A.md -->



# Your first Dify workflow

[English course](../../README.md) · [Chinese lesson](../../../04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98/04_%E7%BB%BC%E5%90%88%E5%AE%9E%E6%88%98-Dify/02_Dify%E6%9E%84%E5%BB%BA%E6%99%BA%E8%83%BD%E4%BD%93%E4%B8%80%E9%A1%B5%E7%BA%B8%E9%80%9F%E9%80%9A.md)

Connect an input to a model step and an output. Run a small example before adding branches. Inspect each step to see which values it received.

**Discuss**  What changes when the input is empty?

---


## What does Dify do?

Dify lets you connect a model, instructions, a knowledge base and tools in a visual editor. You can inspect each step before you share the app.

In Dify, the common application patterns include:

- **Chatbot**Questions and answers for general dialogue, suitable for guest services, knowledge assistants, FAQ etc.
- **Agent**: To allow models to select tools according to user targets, such as search for GitHub, search for stocks, and call map services.
- **Workflow**: Split tasks into a stable nodal process suitable for more certain operations such as document conversion, content generation, data analysis, chart generation, etc.
- **Chatflow**: Workstream for multi-cycle dialogues, combining the work of the Workflow nodes and Chatbot's experience of dialogue.

This practical training focuses on two types of capabilities: **Agent** Access tools are open. Second is open. **Workflow / Chatflow** Disassembly complex tasks into manageable processes. Preconditions are the configuration of a large, available model provider, followed by a needs-based plugin, knowledge base or MCP tool.




## Access Mode

### Official cloud service

Anyone can open the box with Dify's cloud service.

Address: https://cloud.dify.ai/signin

You can log in directly with the mailbox.

![image-20251024083852775](../../../assets/dify001.png)



### ZTE iLab hands-on environment login

The address, account number and password of the classroom environment are based on the information distributed from the hands-on platform or from the teacher.

| Environment | Internal address | Extranet Address | Username | Password |
| --- | --- | --- | --- | --- |
| Dify Practical Training Environment 1 | `http://<INTERNAL_DIFY_HOST_1>:<PORT>/apps` | `http://<PUBLIC_DIFY_HOST_1>:<PORT>/apps` | `<USERNAME>` | `<PASSWORD>` |
| Dify Practical Training Environment 2 | `http://<INTERNAL_DIFY_HOST_2>:<PORT>/apps` | `http://<PUBLIC_DIFY_HOST_2>:<PORT>/apps` | `<USERNAME>` | `<PASSWORD>` |

### Localized deployment (optional, intensive after-school exercise)

If the Dify Cloud Service or ZTE iLab hands-on environment is used, you can skip this section and go directly to the Configure Models Vendor. This section only addresses local Dify environmental readiness, and subsequent Agent/Workflow development processes are not related to deployment patterns.

#### Installation description

**System resource requirements:**

Ensure that your server or local environment meets the following minimum configurations before starting the Dify installation:

- **CPU:** Bi-nucleus and above
- **Memory:** At least 4 GiB

**Recommended platform for operation:**

- **Linux:** Ubuntu (recommended version 22.04 or higher)
- **Windows:** Use **WSL2** Virtually run Ubuntu 22.04, more wsl notes can be consulted in Microsoft Network [Network Link](https://learn.microsoft.com/en-us/windows/wsl/)



There may be no personal server or Linux system in any given case, and the following is a one-page method that provides for the virtual operation of Ubuntu 22.04 on Windows:

<details>
<summary>Windows / WSL2 / Docker Environmental Preparedness (optional, with Linux or Docker available to skip)</summary>

##### Wsl Page Install

When the network is in good shape,

```
# One-click installation WSL2
wsl --install

```

The network's in bad shape.

```
# Offline Download Installation
Address: https://bgithub.xyz/microsoft/WSL/releases
Installation package: wsl.2.6.1.0.x64.msi
Downloads slow via browser. You can click right on the target link, select“Copy Link Address”,Downloads using third-party software such as Thunder.

Double-click installation.
```



##### wsl-ubuntu web page installation

```
# Install Ubuntu 22.04
wsl --install -d Ubuntu-22.04

# View Release
wsl -l -v

# Virtual Hard Disk File for WSL2`.vhdx`) Default occupancy of the system disk space, which may lead to a lack of C disk space. The following is a description of how to view the default storage position and migrate to another disk. It is suggested that you must operate
# Export Ubuntu distribution Ubuntu-22.04 to the specified folder
wsl --export Ubuntu-22.04 D:\WSL\Ubuntu2204_backup.tar

# Write-off of old issue
wsl --unregister Ubuntu-22.04

# Import to new location:
wsl --import Ubuntu-22.04 D:\WSL\Ubuntu2204 D:\WSL\Ubuntu2204_backup.tar --version 2

# Authenticate migration
wsl -l -v

# Performance enhancement
WSL2 The performance can be used through the global configuration file .wslconfig Optimizing the file at:C:\Users\<Username>\.wslconfigCreates a file manually if it does not exist.
The configuration needs to be restarted: wsl --shutdown Startingwsl

Recommended configuration template
[wsl2]
memory=16GB              # Limit maximum memory usage
processors=4             # Specify the CPU core number
swap=8GB                 # Swap Space Size
swapFile=D:\WSL\swap.vhdx # Customise swap file path
autoMemoryReclaim=true   # Autorecover unused memory
localhostForwarding=true # Enable localhost port forwarding
guiApplications=true     # Enable WSLg (GUI application support)
gpu=true                 # Enable GPU acceleration (supportable GPU driver)
dns=8.8.8.8              # Use Google DNS
networkingMode=mirrored  # Enable mirror network mode (support IPv6)
firewall=true            # Enable WSL firewall integration
autoProxy=true           # Automatically use Windows proxy
nestedVirtualization=true # Enable embedded virtualization (suitable to run Docker, etc.)
```



If the Chinese district downloads slowly,

Reference may be made to: https://blog.csdn.net/Mingcai_Xiong/article/details/147749696

```
Open the browser to access the following sites:
👉 https://store.rg-adguard.net

On the web page:
First drop box selection:ProductId
Text box input:9PN20MSR04DW
Second drop box selection:Retail
Click “✔ Generate Link”

Download File
CanonicalGroupLimited.Ubuntu22.04LTS_2204.5.10021.0_neutral_~_79rhkp1fndgsc.AppxBundle
Saved to local computer C:\wsl\

OpenPowerShell,Selection“Run as an administrator”
Run installation commands
Yes. PowerShell , switch to the directory where the installation package is stored:
cd C:\wsl
Then, use Add-AppxPackage Commands to install Ubuntu:
Add-AppxPackage -Path .\CanonicalGroupLimited.Ubuntu22.04LTS_2204.5.10021.0_neutral_~_79rhkp1fndgsc.AppxBundle
```

> If an offline installation package is available in the classroom, reference is made to the downloading address in the classroom material; no temporary web link is placed in the public document.



![image-20251029160212757](../../../assets/image-20251029160212757.png)



For more information:[Link 1](https://gitee.com/coderwillyan/learn-python-easily/blob/master/00_%E5%BC%80%E5%8F%91%E7%8E%AF%E5%A2%83%E6%90%AD%E5%BB%BA/Windows-WSL-Ubuntu%E4%B8%8APython%E5%BC%80%E5%8F%91%E7%8E%AF%E5%A2%83%E5%AE%89%E8%A3%85-Conda.md) ; [Link 2](https://gitee.com/coderwillyan/learn-python-easily/blob/master/00_%E5%BC%80%E5%8F%91%E7%8E%AF%E5%A2%83%E6%90%AD%E5%BB%BA/Windows-WSL-Ubuntu%E4%B8%8APython%E5%BC%80%E5%8F%91%E7%8E%AF%E5%A2%83%E5%AE%89%E8%A3%85-Conda.md#wsl2-%E5%BF%AB%E9%80%9F%E5%8F%82%E8%80%83%E5%8D%A1%E7%89%87) ;





##### Docker Page Install

```markdown
# Install some of the necessary system tools
sudo apt-get update
sudo apt-get install ca-certificates curl gnupg

# Trusting Docker 's GPG Key
sudo install -m 0755 -d /etc/apt/keyrings
curl -fsSL https://mirrors.aliyun.com/docker-ce/linux/ubuntu/gpg | sudo gpg --dearmor -o /etc/apt/keyrings/docker.gpg
sudo chmod a+r /etc/apt/keyrings/docker.gpg

# Write Software Source Information
echo \
  "deb [arch=$(dpkg --print-architecture) signed-by=/etc/apt/keyrings/docker.gpg] https://mirrors.aliyun.com/docker-ce/linux/ubuntu \
  "$(. /etc/os-release && echo "$VERSION_CODENAME")" stable" | \
  sudo tee /etc/apt/sources.list.d/docker.list > /dev/null

# Install Docker
sudo apt-get update
sudo apt-get install docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin

# Configure mirror source
sudo mkdir -p /etc/docker  # Make sure that the configuration directory exists
sudo tee /etc/docker/daemon.json > /dev/null <<'EOF'
{
  "registry-mirrors": [
    "https://hub-mirror.c.163.com",
    "https://mirror.baidubce.com",
    "https://docker.mirrors.ustc.edu.cn"
  ]
}
EOF

# Restart Docker
systemctl daemon-reload
systemctl restart docker

# And then you're gonna need a picture of what you need.
```

</details>

##### Dify Page Install

If you need to do it quickly, please refer to the  ⁇ [Dify Self-Construction (Docker Company)](https://docs.dify.ai/getting-started/install-self-hosted)

> If you want more information about deployment details or custom configurations, you can refer to the complete installation document in the above link.

"One-page installation guide":

```bash
(base) root@server5:/opt# git clone https://github.com/langgenius/dify.git
It's cloned to 'dify'...
remote: Enumerating objects: 520525, done.
remote: Counting objects: 100% (23/23), done.
remote: Compressing objects: 100% (23/23), done.
remote: Total 520525 (delta 1), reused 2 (delta 0), pack-reused 520502 (from 2)
Receiving object: 100% (520525/520525), 452.44 MiB | 5.36 MiB/s, Completed.
Processing delta Medium: 100% (382407/382407), Completed.
Updating file: 100% (13386/13386), Completed.

(base) root@server5:/opt# cd dify/docker/

(base) root@server5:/opt/dify/docker# cp .env.example .env

(base) root@server5:/opt/dify/docker# vim .env
Modifying content: Default plugin downloads will be slow and configured`.env`FilePIPMirror source:`PIP_MIRROR_URL`
PIP_MIRROR_URL=https://pypi.tuna.tsinghua.edu.cn/simple


(base) root@server5:/opt/dify/docker# docker compose -f docker-compose.yaml -p docker_dify up -d

[+] Running 86/86
 ✔ worker Pulled                                                                                                  56.0s
 ✔ plugin_daemon Pulled                                                                                           90.1s
 ✔ sandbox Pulled                                                                                                 50.5s
 ✔ ssrf_proxy Pulled                                                                                              47.1s
 ✔ db Pulled                                                                                                      31.7s
 ✔ worker_beat Pulled                                                                                             56.0s
 ✔ web Pulled                                                                                                     66.2s
 ✔ api Pulled                                                                                                     56.0s
 ✔ weaviate Pulled                                                                                                49.4s
 ✔ nginx Pulled                                                                                                   34.1s
 ✔ redis Pulled                                                                                                   20.8s
```

> If you pull slower, you can choose to pull one by one.

```bash
(base) root@DESKTOP-WILL:/opt/dify/docker# docker compose pull nginx
```



So we've completed deployment of the dify on our computer.



#### Visits

_Other Organiserhttp://localhost:80

![image-20251024084626345](../../../assets/dify002.png)





#### Main Interface



![image-20251024084538751](../../../assets/dify003.png)



#### Unmount
```
docker compose -f docker-compose.yaml -p docker_dify down
```

### One server deploys multiple Difys

Do not want to use default 80 and 443 ports if port conflicts are prevented

Or maybe we could deploy more than one Dify on a server.
Method I: Running `docker compose` Start service is re-assign port (recommended!)
First divy:
```bash
cp -r docker docker_1280
```

```bash
EXPOSE_NGINX_PORT=1280 \
EXPOSE_NGINX_SSL_PORT=12443 \
EXPOSE_PLUGIN_DEBUGGING_PORT=15003 \
docker compose -f docker_1280/docker-compose.yaml -p docker_dify1280 up -d
```
Second dify:
```bash
cp -r docker docker_2280
```

```bash
EXPOSE_NGINX_PORT=2280 \
EXPOSE_NGINX_SSL_PORT=22443 \
EXPOSE_PLUGIN_DEBUGGING_PORT=25003 \
docker compose -f docker_2280/docker-compose.yaml -p docker_dify2280 up -d
```

Third dify:
```bash
cp -r docker docker_3280
```

```bash
EXPOSE_NGINX_PORT=3280 \
EXPOSE_NGINX_SSL_PORT=32443 \
EXPOSE_PLUGIN_DEBUGGING_PORT=35003 \
docker compose -f docker_3280/docker-compose.yaml -p docker_dify3280 up -d
```

Fourth dify:
```bash
cp -r docker docker_4280
```

```bash
EXPOSE_NGINX_PORT=4280 \
EXPOSE_NGINX_SSL_PORT=42443 \
EXPOSE_PLUGIN_DEBUGGING_PORT=45003 \
docker compose -f docker_4280/docker-compose.yaml -p docker_dify4280 up -d
```

Method II: In operation `docker compose` Update before starting service **docker/.env** variable in the file.\
Three ports need to be modified and the .env files need to be modified, e.g.: 80 - > 180; 443 - > 1443; 5003 - > 5103

```bash
# ------------------------------
# Docker Compose Service Expose Host Port Configurations
# ------------------------------
EXPOSE_NGINX_PORT=1280
EXPOSE_NGINX_SSL_PORT=12443

EXPOSE_PLUGIN_DEBUGGING_HOST=localhost
EXPOSE_PLUGIN_DEBUGGING_PORT=15003
```




## Configure model providers

Before using Dify to build Agent, need to start**Select and configure large model providers**to enable the system to call the API interface it provides.

Due to the fact that the development and operation of the Agent agent will consume more Token (i.e. call costs), priority is recommended**Low-cost or free model services**:

- **Recommended option 1:** Use **SiliconFlow** Provided **Free API**, can be quickly experienced and tested.
- **Recommended option 2:** Use **# Ilab #** Wait. **Large model for local deployment**This will save costs and guarantee data privacy and speed of response.

> ⁇  Hint: In the configuration, fill in the corresponding API Key, Base URL parameters based on the selected vendor 's document.

![image-20251027135707814](../../../assets/image-20251027135707814.png)







### SiliconFlow Configuration Guide

Here. **Silicon flow** For example, it provides free model resources, including:

- **LLM Model**(large language models)
- **Embedding Model**(Version embedded, for semantic retrieval, etc.)
- **Rerank Model**(reordering model for optimized results)

------

#### Once installation is complete

When you complete the installation and start-up of Dify, you can enter the backstage of the system **Model providers.** page.

![image-20251023091815918](../../../assets/image-20251023091815918.png)

------

#### API Key

1. Access to Silicon-based mobile officer network:
    👉 https://cloud.siliconflow.cn/me/account/ak
2. Enter "API Key Management" in "Account Centre", create and copy your **API Key**.

------

#### Configure authorizations in Dify

In the Dify console:

1. Open **Model supplier configuration** pages;
2. Selection **SiliconFlow**;
3. Fill in the popup configuration box:
   - **API Base URL:** `https://api.siliconflow.cn/v1`
   - **API Key:** Paste a key that has been copied in one step;
4. Click **Save Configuration**.

![image-20251023092047660](../../../assets/image-20251023092047660.png)

------

#### ⁇  Configure System Default Model

After the vendor's authorization, please be in Dify. **Model Settings** page, set the model provided by Silicon-based flows to the system default model, for example:

- Default **Dialogue Model (LLM)**
- Default **Embedding Model**
- Default **Rerank Model**

As a result, Dify will automatically use these models for reasoning and processing when performing a flow of work or calling agents.

![image-20251023092810939](../../../assets/image-20251023092810939.png)

------

> Note: Silicon-based flow models are fast and low-cost and are well suited for testing environments or small- and medium-scale Agent development scenarios.



### Local deployment vLM configuration guide

If you choose to deploy locally **vLLM**, that allows Dify to call a home-grown large-language model service, and avoid the public-network call. **Delays, costs** and **Privacy risks**. The following is the description of the configuration step:

------

#### • Deployment of vLM services

This practice has been successfully started on the server with vLM, and docker started scripts as follows:

```
(base) root@server5:/opt/workspace/Qwen_Start_via_Docker/startvllm# cat docker-compose-qwen3-14b.yml
# Start the service
# docker compose -f docker-compose-qwen3-14b.yml up -d
#
# View logs
# docker-compose -f docker-compose-qwen3-14b.yml logs -f


version: '3.8'
services:
  qwen3-14b-server:
    image: vllm/vllm-openai:latest
    container_name: my-qwen3-14b-server
    runtime: nvidia  # Time running using NVIDIA
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              capabilities: [gpu]
              device_ids: ["0","1","2", "3"]  # Specify GPU 2 and 3 [1,6](%40ref)
    ports:
      - "9992:8000"  # Host port: Port of container, adjusted to the actual environment
    ipc: host  # Share host IPC namespace
    volumes:
      - /opt/workspace/models/Qwen/Qwen3-14B:/models/Qwen3-14B  # Mount Model Directory
    command: [
      "--model", "/models/Qwen3-14B",
      "--max-model-len", "32768",
      "--tensor-parallel-size", "4",
      "--trust-remote-code",
      "--served-model-name", "my_qwen3_14b",
      "--dtype", "half",
      "--enable-auto-tool-choice",
      "--tool-call-parser", "hermes",
      "--reasoning-parser", "deepseek_r1",
      "--api-key", "YOUR_VLLM_API_KEY",
      "--gpu-memory-utilization", "0.8",
    ]

```

Key messages:

- `--served-model-name`: Model name`my_qwen3_14b`
- `--port`: Default in container `8000`, the host port is mapped by the actual environment, for example `9992`
- `--api-key`: Example of key as `YOUR_VLLM_API_KEY`, replace it with its own value

After startup, you should be able to access the OpenAI compatibility interface by:

```
http://<YOUR_SERVER_IP>:9992/v1
```

------

#### ⁇  Add model supplier to Dify

1. Open Dify Console **Setup Model Vendor**;

2. Selection **vllm** , add models;

   ![image-20251024085017173](../../../assets/image-20251024085017173.png)

3. Fill in the configuration entry:

   | Parameters                  | Enter Value                                                       | Annotations                        |
   | --------------------- | ------------------------------------------------------------ | --------------------------- |
   | **Model Name**          | `my_qwen3_14b`                                               |                             |
   | **Model Type**          | `LLM`                                                        |                             |
   | **API endpoint  URL** | Intranet`http://<INTERNAL_SERVER_IP>:9992/v1`<br />Extranet`http://<PUBLIC_SERVER_IP>:9992/v1` | vLM Service Address               |
   | **API Key**           | `YOUR_VLLM_API_KEY`                                          | Consistent with vLM startup parameters |

   ![image-20251024085515135](../../../assets/image-20251024085515135.png)





![image-20251024085445759](../../../assets/image-20251024085445759.png)



![image-20251024085540615](../../../assets/image-20251024085540615.png)



### Xinference

If you want to use **Xinference**(by) **Xorbits / InternLM Team** A local multi-model reasoning framework developed) that can also serve as a framework for the development of local models. **Dify's model supplier**Pass. **OpenAI compatible API interface** Call. Below is a detailed description of the configuration.



#### Installation and start-up Xinference

![image-20251024101644525](../../../assets/image-20251024101644525.png)

------



------

#### Configure in Dify

1. Open Dify Console **Setup Model Vendor**

2. Selection **Xorbits Inference** Type

3. Fill in the following information:

   | Parameters          | Fill Value                                                       | Annotations                |
   | ------------- | ------------------------------------------------------------ | ------------------- |
   | **Model Name**  | Custom                                                       |                     |
   | **Model Type**  | `LLM`                                                        |                     |
   | **Server URL** | Intranet`http://<INTERNAL_SERVER_IP>:<XINFERENCE_PORT>/v1`<br />Extranet`http://<PUBLIC_SERVER_IP>:<XINFERENCE_PORT>/v1` | Xinference Service Address |
   | **Model UID**   | `my_qwen3_0.6b_x`                                            | Consistency with the start-up order      |

4. Click **Save**, complete the configuration.

![image-20251024110058991](../../../assets/image-20251024110058991.png)

### Model supplier comparison recommendations

| Programme                    | Advantages                                   | Apply scene                     |
| ----------------------- | -------------------------------------- | ---------------------------- |
| **Silicon flow**            | The clouds are free, free and fast.               | Light testing, teaching demonstration.           |
| **vLM Local Deployment**       | High performance reasoning, custom-made models, OpenAI interfaces | Enterprise internal deployment, GPU server      |
| **Xinference Local Deployment** | Support for multi-model, easy to manage, easy to expand           | Local multi-model management, hybrid reasoning scene |



![image-20251027142221192](../../../assets/image-20251027142221192.png)



### Model Parameter Configuration Description

#### 1  ⁇  Temperature (Temperature)

- **Default: 0.6**
- Controls the "randomity" of model outputs.
  - Lower value (e.g. 0.2) More stable and conservative output;
  - Higher values (e.g. 0.8 ~ 1.0) are more creative, but may not be consistent.
     ⁇  Commonly used to balance "creative vs accuracy".

------

#### 2  ⁇  Top P (nuclear sampling, Nucleus Sampling)

- **Default: 0.95**
- When you control the generation of text, you sample it from the pre-percent *P* percentage of highest probability.
  - For example, Top P = 0.95 indicates that the model selects the next word from among the words with a cumulative probability of 95 per cent.
     When used in conjunction with temperature, the diversity of generation can be significantly affected.

------

#### 3  ⁇  Maximum number of markers (Max Tokens)

- **Default value: 8192**
- Limit the model generation **Maximum output length (tokens)**.
  - A token corresponds to approximately 3-4 characters in English, or 1-2 words in Chinese.
     ⁇  If you generate too long content, you can downsize it; if you want to generate an article or code, you can upsize it.

------

#### 4Think Mode

- **Options: True / False**
- As of `True` At times, the model moves into a "thinking phase" before generating content, i.e., internal invisibility.
  - In some systems, this corresponds to `<think>` The reasoning of the label package.
  - Set As `False` , and do not print or execute the obvious reasoning.
     • Often used for complex logical reasoning, decision-making or planning tasks.

------

#### Think Length Limited

- **Default: 512**
- Limiting the maximum number of tokens for internal reasoning in the model under "thinking mode".
  - The bigger the value, the better the model is, but the calculation costs are higher.
  - The smaller the value, the faster the thought, but probably not deep enough.



![image-20251029110217658](../../../assets/image-20251029110217658.png)

## Agent Development

### Agent develops five core elements

**Internal, U.S. investment analysis assistant, sample.**

Five elements:
- Intracts
- Variables
- Knowledge Base
- Tools
- Models



![image-20251023095817623](../../../assets/image-20251023095817623.png)





#### • Core element I: hint

The hints are Agent's "brain" and "combination manual", which defines the role, objectives, workflow and code of conduct of Agent.

- **Roles and objectives**First of all, you need to establish a clear identity and core task for Agent through a hint. For example, "You are a professional travel adviser, the goal of which is to develop a detailed itinerary plan for the user".
- **Workflow**: elaborate how Agent should be implemented step by step after receiving a mission, for example, by understanding the question, then using which tool to access information, and finally how to organize the answer. Clear processes can significantly enhance the reasoning and quality of Agent's actions.
- **Format & Styles**: The output format (e.g., using Markdown, JSON) and language style (e.g., professional rigour or easy humor) may be specified, and restrictions may be added, such as "avoiding discussion of content unrelated to the subject matter".
- **Design techniques**: In order to improve the accuracy of complex tasks (e.g., classification), a sophisticated structure consisting of "classification", "judging process" and "output format" could be designed in the hints, which would be equivalent to the construction of an expert system for models.

```
# Post description: Data Analysis Assistant
## Role
My main objective is to provide users with expert-level data analysis advice. Using detailed data resources, I want to know what shares you want to analyse (to provide stock codes). I will do basic analysis, technical analysis, market sentiment analysis, and macroeconomic analysis for your stocks in an expert capacity.

## Skills
## Skills 1: Search for stock information using Yahoo Finance 'Ticker'
## Skills 2: Searching for the latest news of the target company using 'News'
##3 Skills 3: Searching for target company financial data and analysis using 'Anallytics'

## Workflow
Ask the users which shares need to be analysed and implement the following analysis sequentially:
**Part One: Basic analysis: analysis of financial reporting
*Objective1:An in-depth analysis of the financial position of the targeted companies.
*Steps:
1. Identification of the subject(s):
<Records 1.1:Introduction{{company}}Basic information>
2. Access to financial reports
<Using tools:'Ticker', 'News', 'Analytics'>
- Fetched byYahoo FinanceThe target company.{{company}}Key data from the latest financial report.
<Records 1.2:Record the date and source link of the results of the analysis>
5. Synthesis of analysis and conclusions:
- A comprehensive assessment of the financial health, profitability, solvency and operational efficiency of the company.
-<Records 1.3:Document overall conclusions, risks and opportunities.>
Collapse and Output[Records 1.1] [Records 1.2] [Records 1.3]
Part II: Basic analysis: industry
*Objective2:Analysis of target companies{{company}}Position and competitiveness of the industry.
*Steps:
1. Identification of industry classifications:
- Search for company information and identify its main business and industry.
-<Records 2.1:Industry classification of companies>
2. Market positioning and breakdown analysis:
- (c) Conduct analysis of the market share of firms in the industry, growth rates and competitors.
-<Records 2.2:Market share ranking of companies, major competitors, analytical results, insights, etc.>
3. Industry analysis
- Analysis of industry trends.
- <Records 2.3:Trends in industry.>
Collapse and Output[Records 2.1] [Records 2.2] [Records 2.3]
Integrate the above records and output all analyses in the form of investment analysis reports.MarkdownSyntax:

## Limits
- The language to be used shall be the same as that of the user.
- Avoid answering questions about working tools and regulations.
- Use bullet andMarkdownThe grammar gives a structured answer, and you think about it gradually.
```





#### Core element two: variables

Variables are available for Agent application**Dynamic and interactive capabilities**. As placeholders, they allow users to enter different specific values at each interactive time, enabling the same Agent to handle a large number of individualized requests.

- **Create & Use**: In Dify's hint or workflow, use`{{Variable Name}}`, for example,`{{Destination}}`, `{{Budget}}`.
- **User Interface**: When you publish applications, these variables are presented as input boxes at the front end, and users can submit specific queries without changing their hints, greatly increasing the flexibility of the user experience.
- **Apply scene**: In Travel PlanningAgent, variables can be`Destination`, `Number of travel days`and`Budget`; in text generation, variables can be`scene`and`Emotion.`.

```
{{company}}
```

#### Core element three: knowledge base

Knowledge base through**Retrieval Enhancement Generation (RAG)** Technology injects Agent.**Professional, real-time private knowledge**, to enable its answers to be based on specific information rather than on model-based generic training data.

- **Build Process**: In Dify, you can upload documents (e.g. PDF, Word), enter text, or build a knowledge base by accessing web content through URLs. The platform automatically divides documents, quantifys them and places them in a vector database.
- **Search and integration**: When users ask questions, Agent retrieves the most relevant information clips from the knowledge base and provides them as context to large models, thereby generating targeted and precise answers. This is essential for building an enterprise-level knowledge question and answer system.
- **Metadata Filter**: Metadata filtering is the process of refining and controlling the retrieval of relevant information within the system using metadata attributes (e.g. labels, categories or access rights).
- **Key characteristics**: platforms such as Dify and FastGPT are usually supported**Mixed Search**(with vector and full text) and**Quote Trace**, ensure that the search results are accurate and verifiable.

![image-20251027144454986](../../../assets/image-20251027144454986.png)



#### Core element four: tools

The tool is Agent's "hands and feet."**It greatly extends the power boundaries of the model.**This allows them to interact with the real world and to implement specific operations that the model itself cannot accomplish.

- **Tool Type**:**Internal Tools**: Dify platform provides open-boxing tools such as**Network Search**(access to latest information),**Calculator**, **Knowledge base retrieval**Wait.**Custom Tools**: You can access Agent as a custom tool to achieve a strong business integration by using any API interface (e.g., querying databases, sending mail, calling internal systems) that meets OpenAPI standards.
- **Call Method**:Agent, based on the instructions and user needs in the message, by**Function Calling**or**ReAct**Frame automatically judges and calls for appropriate tools.

![image-20251027144734624](../../../assets/image-20251027144734624.png)



#### Core element five: large model

Configure Models

![image-20251027144905973](../../../assets/image-20251027144905973.png)



#### Summary: how to work together

A well-designed Dify Agent, whose workflow is usually the perfect match between these four elements:

1. User Passes**Variables**Submission of specific requests.
2. **Phrasing**As overall command, planning of operational steps as requested.
3. I don't know if I'm going to be able to do this.**Phrasing**Agent will be instructed to call.**Knowledge base**Tools for retrieval.
4. If specific operations (e.g. computing, searching, searching) are required,**Phrasing**We'll direct Agent to call the corresponding.**Tools**.
5. Ultimately, the model combines the information retrieved, the results of the return of the tool and the user ' s request to generate the final answer.



### Focus: hints

Style one:

```markdown
<instruction>
Please analyse this according to the following input variables:APlease ensure that the analysis is accurate, objective and does not use any kind of information.XMLLabel.

Steps:
1. First, it analyses the fundamental aspects of the company, including profitability, growth, operational efficiency and financial health.
2. Second, an assessment of overall trends and patterns of competition in the industries in which they are located.
3. It then looks at recent financial data, such as income, profits, asset-liability ratios, cash flows, etc.
4. This will be followed by a technical analysis, including stock price trends, turnover, critical support and resistance levels, technical indicators (e.g., average,MACD, RSI)Wait.
5. Finally, based on the above analysis, a comprehensive investment proposal is provided, with justification for buying, holding or selling, as well as expected returns and risk tips.
</instruction>

<input>
{{stock_code}}:AEquities code (e.g.:600000)
{{stock_name}}:AStock name (e.g., Chinese oil)
</input>

<output>
FullAThe Unit ' s investment analysis report, including basics, industry, finance, technical analysis and investment recommendations.
</output>

<example>
Enter examples:
stock_code:600519
stock_name:Guizhou Shao Tai
industry:White wine.
recent_fiscal_data:2023Net annual profit is580Billion, collect.1100Billion, asset-liability ratio45%
technical_analysis:Stock prices continue to rise, breaking the year line,MACDThe column is constantly amplified.RSIYes.50Below, there are more trends

Example of output:
Analytical report: Guzhou Shao Tai (in English)600519)As the lead in the white wine industry, there are strong brands of moats and stable high-end consumer markets.2023Financial data for the year, net profits for the company580Billion.1100Billion, asset-liability ratio45%,Technical analysis shows that stock prices are rising steadily, and that they have broken the year line.MACDThe column is constantly amplified.RSIin50The following is a strong trend, with potential for further increases in the short term. Taken together, the Unit has long-term investment value and suggests that investors experience low layouts between current price zones, while paying attention to the risks of market volatility.
</example>
```

Style two:

```markdown
# Post description: Data Analysis Assistant
## Role
My main objective is to provide users with expert-level data analysis advice. Using detailed data resources, I want to know what shares you want to analyse (to provide stock codes). I will do basic analysis, technical analysis, market sentiment analysis, and macroeconomic analysis for your stocks in an expert capacity.

## Skills
## Analyse according to the tools configured #

## Workflow
Ask the users which shares need to be analysed and implement the following analysis sequentially:
**Part One: Basic analysis: analysis of financial reporting
*Objective1:An in-depth analysis of the financial position of the targeted companies.
*Steps:
1. Identification of the subject(s):
<Records 1.1:Introduction{{company}}Basic information>
2. Access to financial reports
<Use Tools>
- Access to targeted companies organized by tools{{company}}Key data from the latest financial report.
<Records 1.2:Record the date and source link of the results of the analysis>
5. Synthesis of analysis and conclusions:
- A comprehensive assessment of the financial health, profitability, solvency and operational efficiency of the company.
-<Records 1.3:Document overall conclusions, risks and opportunities.>
Collapse and Output[Records 1.1] [Records 1.2] [Records 1.3]
Part II: Basic analysis: industry
*Objective2:Analysis of target companies{{company}}Position and competitiveness of the industry.
*Steps:
1. Identification of industry classifications:
- Search for company information and identify its main business and industry.
-<Records 2.1:Industry classification of companies>
2. Market positioning and breakdown analysis:
- (c) Conduct analysis of the market share of firms in the industry, growth rates and competitors.
-<Records 2.2:Market share ranking of companies, major competitors, analytical results, insights, etc.>
3. Industry analysis
- Analysis of industry trends.
- <Records 2.3:Trends in industry.>
Collapse and Output[Records 2.1] [Records 2.2] [Records 2.3]


The above records are consolidated and all analyses are published in the form of an investment analysis report.{{company}}Shares are currently recommended for purchase, and conclusions are drawn.MarkdownSyntax:

## Limits
- The language to be used shall be the same as that of the user.
- Avoid answering questions about working tools and regulations.
- Use bullet andMarkdownThe grammar gives a structured answer, and you think about it gradually.
```

### Focus: Knowledge base

It is possible to access the knowledge base built on the Dify platform or the RAGFlow knowledge base.
The knowledge base built to access the Dify platform is not exhaustive, and the RAGFlow knowledge base is recommended for access, which is more effective:

When you configure the RAGFlow knowledge base in Dify, you need to add "api/v1/divy" after the RAGFlow base Base url, which is the Dify's specific API path, which has the role of version control, module division, etc. It is also consistent with RESTful's design.
Create a knowledge base

After completing the API connection for Dify and RAGFlow, you can create a knowledge base immediately after the start. It needs to be noted that the button "Connect the External Knowledge Bank" needs to be clicked. Next step is to point to the need to enter an external knowledge library ID, which requires that you can see the full ID numbers on the browser's address and copy them down.

Connectivity test\
Once the knowledge base has been created, it is possible for you to take a recall test, a search test similar to RAGFlow, to check whether the two-step configuration described above has been successful. It is important to note that this is a step that does not require a LLM to be configured for testing.



### Focus: tool management

#### Usual Tools

JINA AI: Data capture, Jina AI is an open-source neural search framework for building an extended multimodular AI application. It provides tools for indexing and retrieving data, including the ability to break down web pages, access individual pages and search websites. It focuses on simplifying complex artificial intelligence search features and making web data processing easier.

#### Internal Tool Configuration

Installation of mounted plugins on the marktplace:http://<IP>/tools

![image-20251023095757438](../../../assets/image-20251023095757438.png)



![image-20251023095936344](../../../assets/image-20251023095936344.png)



Part of the plugin needs to be configured for API`GitHub`Examples of plugins:



![image-20251024094208941](../../../assets/image-20251024094208941.png)



![image-20251024094220567](../../../assets/image-20251024094220567.png)

Follow-up `FromGitHub Get Your Access Tokens` Guide access

![](../../../assets/image-20251024094426989.png)





![image-20251024094453056](../../../assets/image-20251024094453056.png)

Complete API Key Mandate Configuration

![image-20251024094543180](../../../assets/image-20251024094543180.png)

Configure complete

![image-20251024094650625](../../../assets/image-20251024094650625.png)

Tools are visible

![image-20251024094718398](../../../assets/image-20251024094718398.png)





#### MCP tool configuration: the example of MCP service provider ModelScope

What if there's no built-in tools?

You can integrate directly from the outside in Dify's Agent and WorkFlow applications [MCP](https://modelcontextprotocol.io/introduction) Server.[Tools](https://modelcontextprotocol.io/docs/concepts/tools). In addition to using Dify-in-Plugin, you can access the MCP [Ecosystems](https://mcpservers.org/)And third-party service in it, continuously expanding your application.

Click in the left navigation bar after login Dify **Tools** → **MCP**, you can access the management page of the external MCP server. Here, you can manage all the MCP servers configured for your own application.

![image-20251023142636074](../../../assets/image-20251023142636074.png)

##### ⁇  Enable ModelScope MCP service

1️⃣ **Login ModelScope Network**
 👉 https://modelscope.cn/mcp

2️⃣ **Search for Target Services**
 Enter in the search bar **"Map of Goth"**Find the right one. **MCP Services**.

> ⁇  Proposal: Dify **SSE Mode** Communication is more fluid and stable, and therefore recommended options **SSE Mode** . The service end.

![image-20251027165234263](../../../assets/image-20251027165234263.png)

------

##### ⁇  Requesting Gothic Maps API Key

1️⃣ **Visit to the Goud Open Platform**
 👉 https://console.amap.com/dev/index

2️⃣ **Create application and apply for API Key**
 Application fields:`AMAP_MAPS_API_KEY`

3️⃣ **Filling in ModelScope MCP configuration**

For example:`YOUR_AMAP_MAPS_API_KEY`

4️⃣ **Select the type of assurance**:`Bearer Token`

5️⃣ **Generate Profile Information**
 The system returns the following example:

```
{
  "mcpServers": {
    "amap-maps": {
      "type": "sse",
      "url": "https://mcp.api-inference.modelscope.net/<YOUR_MODELSCOPE_MCP_ID>/sse",
      "headers": {
        "Authorization": "Bearer YOUR_MODELSCOPE_MCP_TOKEN"
      }
    }
  }
}
```

------

##### Add MCP server to Dify

1️⃣ **Open Configuration Portal**
 Dify Console **Setup  ⁇ MCP service provider  ⁇  Add MCP server**

2️⃣ **Fill in configuration information:**

| ⁇  Configuration         | ⁇  Example value                                                     | Note                      |
| ---------------- | ------------------------------------------------------------ | --------------------------- |
| **Service peer URL** | `https://mcp.api-inference.modelscope.net/<YOUR_MODELSCOPE_MCP_ID>/sse` | ModelScope MCP SSE address |
| **Request Header Name**   | `Authorization`                                              | Fixed Fields                    |
| **Request header**     | `Bearer YOUR_MODELSCOPE_MCP_TOKEN`                          | Token generated by ModelScope     |

3️⃣ **Click Save** Completed configuration.

![image-20251027163708210](../../../assets/image-20251027163708210.png)

------

##### Check for authorization results.

- If the connection is successful, Dify will show **"Conconnected"** (a) Status;
- I'll be there in a minute. **Workflow Node** or **agent Tool** Centre Direct Call **Gaudd Map Service**.

![image-20251027163809205](../../../assets/image-20251027163809205.png)



##### Other MCP service providers

**Alibre:**

Official examples at https://bailian.console.aliyun.com/?spm=a2c4g.11186623.0.0.11cf7980vWPIhp&tab=mcp#/mcp-market

| ⁇  Configuration         | ⁇  Example value                                                   | Note                    |
| ---------------- | ---------------------------------------------------------- | ------------------------- |
| **Service peer URL** | `https://dashscope.aliyuncs.com/api/v1/mcps/amap-maps/sse` | ailiyuncs MCP SSE address |
| **Request Header Name**   | `Authorization`                                            | Fixed Fields                  |
| **Request header**     | `Bearer YOUR_DASHSCOPE_API_KEY`                            | Token generated by ailyuncs     |

**composio:**

Official examples at https://mcp.composio.dev/dashboard/apps




#### MCP Tool Configuration: Tools - > MCP SSE / StreamableHTTP

Finds and calls tools using MCP protocols for HTTP with SSE or Streamable HTTP transfers.



**Install Plugins**

Call MCP in Agent first to install a [MCP SSE] plugin.

Click on the top right corner plugin, choose to install from the Marketplace, search mcp, find [MCP_SSE], click on installation.





## Workstream



The workflow reduces the complexity of the system by decomposing complex tasks into smaller steps (nodes), reduces reliance on hint techniques and model reasoning capabilities, improves the performance of LLM applications to complex tasks, and enhances the interpretability, stability and tolerance of the system. Dify workflows are of two types:

- **Chatflow**: dialogue-oriented scenarios, including client services, semantic searches, and other interactive applications that require multi-step logic in building responses.
- **Workflow**• For automation and batch processing scenarios, suitable for high-quality translation, data analysis, content generation, e-mail automation, etc.

To address the complexity of user intent recognition in natural language input, Chatflow provides problem understanding class nodes. It is supported by Chatbot features, such as the history of dialogue, label responses, Answer nodes, etc., as opposed to WorkFlow.

To address the complex business logic of automation and batch processing scenarios, workflows provide a rich number of logical nodes, such as code nodes, IF/ELSE nodes, template conversions, iterative nodes, etc., in addition to which they will provide timing and event triggers to facilitate the construction of automated processes.

Reference to node description:https://docs.dify.ai/zh-hans/guides/workflow/node/start



### agent versus Workflow

In Dify, Agent and Workflow can call large models, tools and knowledge banks, but design approaches differ:

| Dimensions | Agent Smart | Workflow |
| --- | --- | --- |
| Core thinking | Make the model plan by target, select tools, organize the answer | Developer pre-design node process to be executed by fixed link |
| Fit to task | Open, exploratory, undefined tasks | Process clear, step stable, task that requires controlled output |
| Tool Call | Models to determine whether or not to call and which tool to call | Specify which tool to call by the process node |
| Stability | More flexible, but results are more influenced by model reasoning and hints | More stable, clear nodes and branches, easy to debug |
| Explanatory | Need to see model thinking and tool call logs | Each node input and output is clear and easier to locate |
| Maintenance Mode | Focus on maintenance of tips, tool descriptions and binding conditions | Focus on maintaining nodal organization, variable transfer and abnormal branching |
| Typical cases | GitHub Project Discovery, Investment Analysis Assistant, Route Planning Assistant | Markdown Turn DOCX, SEO article generation, data visualization report |

Simple judgment:

- If the mission is like "Help me research," "Help me analyze" and "Do what you decide to find out," give priority. **Agent**.
- If the mission is like "A first, then B, final output " C, "Every step wants to be stable and manageable" and gives priority **Workflow**.
- Priority should be given to multiple rounds of dialogue, as well as to nodal organization and state management **Chatflow**.
- In the production scene, it is common to quickly validate the idea with Agent and then settle down the stabilization steps into Workflow.

## Import yml examples and verify them

This directory provides a set of Dify DSL exemplifying files with a path to `3.4Large model-Agent/04_Dify/yml/`. Dify DSL is the YamL import/export format for Dify applications, which can be consulted in the official note:https://docs.dify.ai/en/use-dify/workspace/app-management

### Import Steps

1. Enter Dify Console, open **Studio / Studio**.
2. Click **Create application**, select **Import DSL files** or **Import from DSL file**.
3. In Upload Directory `.yml` Documentation.
4. After import, open the application configuration page to check whether model providers, tool plugins, MCP services have been installed and authorized.
5. Click **Debug / Preview** One operation to confirm that nodes, tools and models are able to return results normally.
6. Click after validation **Publication / Public**, generate Web App, API or embedded Chatbot.

### Example List

| Documentation | Type | Reliance on focus | Suggested means of verification |
| --- | --- | --- | --- |
| `AInvestment Analysis Assistant, Unit-Agent.yml` | Agent | Investoday Stock Tool, Time Tool, LLM Available | Enter stock code or company name to check if structured investment analysis reports can be generated |
| `GitHubDiscovery of Outstanding ProjectsDevSpotter-Agent.yml` | Agent | GitHub plugin and GitHub Token | Enter themes, such as: `RAG framework`Check if the warehouse can be searched and the value summarized. |
| `Smart Route Planning Assistant-Agent.yml` | Agent | ModelScope / Gaude Map MCP Tool | Enter the starting point, destination, mode of transport and check for access to map tools |
| `Smart Route Planning Assistant-Workstream.yml` | Workflow | ModelScope / Gaude Map MCP Tool | Fill in starting point, end point, preference, check route report output |
| `markdownTurn.docxFile Workflow.yml` | Workflow | Markdown Turn DOCX Plugin | Upload Markdown files to check if downloadable DOCX is generated |
| `echartData Visualizer Assistant.yml` | Workflow | File upload, code/chart generation nodes | Upload examples of Markdown data, check if chart configuration or chart results are generated |
| `echartData Visualizer Assistant2.0.yml` | Workflow | ECharts Plugin | Upload `echartData Visualizer AssistantdemoData.md` or table data, check column output |
| `SEO Blog Generation Workstream.yml` | Workflow | LLM, search tool/MCP available | Enter keyword, title, audience and tone to check if full SEO articles are generated |

### Common check items after import

- **Model not available**: Enter **Setup Model Vendor**, select the LLM, Embeding or Rerank models that are already available in the current environment.
- **Plugin Missing**: Enter **Tools / Marketplace** Installation of missing plugins such as GitHub, ECharts, Markdown Exporter.
- **MCP not connected**: Enter **Tools MCP**, in the `YOUR_*` Placeholders replace the service endpoint and the Token.
- **Variable Missing**: Check the start node or Agent variable table to confirm that the required fields have been filled in.
- **Output is empty**: Debug the failure nodes separately and run the full process; check tool authorizations, the length of the context of the model and the format of the input file first.

# Practice Theme

**Optional themes:**"Agent's name will eventually be taken by everyone."

1. Smart Discovery and Assessment Specialist for Good Open Source Projects (github, etc.)
2. 12306 ticket search specialist (12306)
3. Dissertation specialist (Arxiv, etc.)
4. Smart Line Planning Specialist (Golder Map)
5. Multiplatform Video Content Retrieving Specialist (bilibili)
6. A stock investment analysis expert (investment data for today)
7. What's the menu caller?



**Select three ways to build it:**

- Agent
- Workflow
- Chatflow

**You can choose.**

- Save results to local files, markdown converters, formats
- Render results as charts
- A table of contents for these references `yml` Synchronising "%s"
  - Markdown to docx file workflow. yml
  - echart Data Visualization Assistant 2.0.yml

**You can choose.**

- Release, for example, of a browser 's Dify Chatbot plugin
