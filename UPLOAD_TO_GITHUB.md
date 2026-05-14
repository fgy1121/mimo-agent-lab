# 上传到 GitHub 的步骤

下面假设你已经安装 Git，并且已经登录 GitHub。

## 方式一：命令行上传

### 1. 进入项目目录

```bash
cd mimo-agent-lab
```

### 2. 初始化 Git

```bash
git init
git add .
git commit -m "Initial commit: MiMo Agent Lab"
```

### 3. 在 GitHub 创建空仓库

建议仓库名：

```text
mimo-agent-lab
```

不要勾选自动生成 README，因为本项目已经包含 README。

### 4. 绑定远程仓库

把下面的 `your-name` 改成你的 GitHub 用户名：

```bash
git branch -M main
git remote add origin https://github.com/your-name/mimo-agent-lab.git
git push -u origin main
```

## 方式二：网页上传

1. 打开 GitHub；
2. New repository；
3. 仓库名填写 `mimo-agent-lab`；
4. 创建空仓库；
5. 点击 “uploading an existing file”；
6. 上传本项目解压后的所有文件；
7. Commit changes。

## 提交 MiMo Token 申请时建议填写

项目链接：

```text
https://github.com/你的用户名/mimo-agent-lab
```

证明材料建议：

- README 页面截图；
- docs/PROJECT_PROPOSAL.md；
- docs/TOKEN_USAGE_ESTIMATE.md；
- Demo 运行截图；
- 后续博客、视频或评测链接。
