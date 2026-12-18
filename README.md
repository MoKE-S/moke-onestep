# 墨客一键端 · 开源公开版

> **公开版本，请勿相信倒卖和收费开服**
> **墨客一键端，交流群 962520537**

一句话形态：**一个文件，拉下来，给执行权限，直接跑。成品包和全部 Docker 离线镜像都内嵌在这个文件里，运行即自动解压、自动 `docker load`，不联网拉源码、不拉镜像、不在本机构建。**

```bash
curl -fL https://github.com/MickeyJio/moke-onestep/releases/download/v1.2.0/moke -o moke
chmod +x moke
./moke
```

文件约 380 MB（安装器 + 成品部署包 + 5 个镜像的离线 tar.gz）。

---

## 一、跑起来是什么样

```
╔══════════════════════════════════════════════════════════╗
║  墨 客 一 键 端   开源公开版 v1.2.0                      ║
╠══════════════════════════════════════════════════════════╣
║  公开版本，请勿相信倒卖和收费开服                        ║
║  墨客一键端，交流群962520537                             ║
╚══════════════════════════════════════════════════════════╝

  1) 一键安装（解压成品包 → 自动配置 → 加载离线镜像启动）
  2) 启动服务
  3) 停止服务
  4) 重启服务
  5) 查看状态
  6) 实时日志
  7) 刷新对外 IP
  8) 环境自检
  9) 查看 GM Token
  r) 重新解压成品包（保留数据）
  u) 卸载
  0) 退出
```

不想进菜单也可以直接下命令：`./moke install`、`./moke extract`、`./moke token`、`./moke doctor`。

---

## 二、`moke` 里面装了什么

`moke` = 启动菜单脚本 + 内嵌的成品部署包（`moke-onestep-v1.0.0-linux.tar.gz`），包内包含：

```
/opt/moke-onestep/
├── server/                    # ServerS5A9 开源服务端源码（.NET 10 + Rust 组队中继）
├── purplemagic/                # PurpleMagic 网关 / GM 服务 / 登录器源码，GM 工作台为墨客黑金主题
├── images/moke-images.tar.gz   # 离线镜像包（docker load 用）
├── docker-compose.yml          # MariaDB + 服务端 + PlayerGateway + GMService + Nginx
├── moke.sh                     # 包内一键脚本（install/start/stop/…）
├── scripts/common.sh           # 内存检测、swap、IP 识别、Docker 检查
├── scripts/render-config.py    # 依据 Script.pvf 的 SHA256 生成各服务配置
└── runtime/resources/          # 放 Script.pvf 的地方
```

离线镜像包里是 5 个镜像：

| 镜像 | 用途 |
|---|---|
| `mariadb:10.11` | 数据库 |
| `nginx:1.28-bookworm` | GM 工作台 HTTPS 入口 |
| `mcr.microsoft.com/dotnet/aspnet:10.0` | 服务端运行时基础层 |
| `moke-server:local` | 墨客服务端（.NET 10 发布产物 + 启动脚本） |
| `moke-purplemagic:local` | 墨客网关 + GM 服务 + GM 工作台前端（墨客黑金主题） |

解压时会先对尾部内嵌包做 **SHA256 校验**，校验不过直接停；解压只覆盖程序文件，`runtime/resources/Script.pvf`、`runtime/data` 不会被删。

---

## 三、`install` 做了什么

1. **校验并解压内嵌成品包**到 `/opt/moke-onestep`（已解压过则跳过）。
2. 进入包内 `moke.sh install`：
   - 补基础工具（openssl / python3 / curl / iproute2 / util-linux）；
   - 识别对外 IP：`ip route get` → `hostname -I`（可用 `MOKE_PUBLIC_IP=` 指定）；
   - **内存低于 16 GB 时自动建 8 GB swap**（`/swapfile-moke`，写入 `/etc/fstab`，空间不足时明确报错而不是写满盘）；
   - 没有 Docker 则装 Docker Engine 与 Compose 插件（这一步需要联网装 docker 软件包）；
   - 生成随机数据库密码、GM 令牌、服务间令牌，写入 `.env`（600）；
   - 生成覆盖当前 IP 的自签 HTTPS 证书；
   - 校验 `runtime/resources/Script.pvf`（缺失就停，提示放置路径）；
   - 渲染配置；
   - **`docker load -i images/moke-images.tar.gz` 加载 5 个离线镜像**；
   - `docker compose up -d --no-build --pull never` 直接起容器，不联网、不构建；
   - 打印 GM 工作台地址与令牌。

---

## 四、端口与访问

| 用途 | 端口 | 说明 |
|---|---|---|
| 频道 | 23100/tcp | 需在安全组放行 |
| 游戏 | 23101/tcp | 需在安全组放行 |
| 原生 | 23106/tcp | 需在安全组放行 |
| 频道入口段 | 23300-23359/tcp | 需在安全组放行 |
| 组队中继 | 30000-30063/udp | 需在安全组放行 |
| GM 工作台 | 18443/tcp（HTTPS，自签） | `https://IP:18443/console/` |
| GM 接口 | 127.0.0.1:23103 | 仅本机 |
| 充值 / 内嵌网页 | 127.0.0.1:23104 | 仅本机 |

GM Token 在安装结束打印，也存在 `runtime/credentials.txt`，随时 `./moke token` 可查。

---

## 五、前置条件

- **一台 Linux x86_64 服务器/虚拟机**：建议 4 核、16 GB 内存、30 GB 以上磁盘，root 或 sudo。
- **`Script.pvf`**：本包不附带任何客户端、PVF、美术资源；放到 `/opt/moke-onestep/runtime/resources/Script.pvf`，与客户端必须匹配。
- **Docker/Compose 本身**：若机器还没装 Docker，`install` 会联网安装 docker 软件包；镜像本身全部来自内嵌的离线包，不从任何镜像源拉取。
- 机器还没装 Docker 且完全断网时，请先离线装好 Docker Engine + compose 插件。

---

## 六、常用操作

```bash
./moke install          # 解压 + 加载镜像 + 一键装
./moke extract          # 只解压，不动其他
./moke status           # 容器状态
./moke logs             # 实时日志
./moke ip               # 重识 IP 并刷新配置、重建证书
./moke doctor           # 环境自检（IP/内存/swap/PVF/Docker/证书）
./moke token            # 看 GM Token
./moke uninstall        # 停服务，可选删除安装目录
```

**换 PVF**：替换 `runtime/resources/Script.pvf` 后重跑 `./moke install`（SHA256 变了会重渲染配置）。

**改安装目录**：`MOKE_HOME=/data/moke ./moke install`。

**重来一次**：`./moke` 菜单选 `r`，只覆盖程序文件，数据与 PVF 保留。

---

## 七、开源来源与许可

| 组件 | 来源 | 许可 |
|---|---|---|
| 服务端（DNF 95 级，C#/.NET 10 + Rust UDP 组队中继 + MariaDB 10.11） | [Cec1c/ServerS5A9](https://github.com/Cec1c/ServerS5A9) | GPL-3.0 |
| 网关 / GM / 登录器 | [Cec1c/PurpleMagic](https://github.com/Cec1c/PurpleMagic) | GPL-3.0 |

本一键端只做**部署编排与成品打包**。业务代码原样来自上述两个 GPL-3.0 项目，未做闭源改动。品牌名、主题配色、公告文案替换不改变许可义务；再分发时请一并保留 GPL-3.0 授权与源码获取方式。

本包**不包含**任何商业端的加密载荷、破解补丁、付费脚本或他人私有组件。

---

## 八、公告

服务端进入世界时会下发一条横幅公告，登录器启动时会弹一个不可点空白关闭的弹窗，内容均为：

> **公开版本，请勿相信倒卖和收费开服**
> 墨客一键端，交流群 962520537

---

## 九、构建与再打包（开发者）

```bash
# 1. 把离线镜像包放进 package/moke-onestep/images/moke-images.tar.gz
python build_release.py   # 生成 dist/moke-onestep-v1.0.0-linux.tar.gz（含镜像）
python build_moke.py      # 把 dist 成品包内嵌进 moke.stub，拼出单文件 moke
```

镜像来源：`moke-server:local` 由本地 `dotnet publish -r linux-x64` 的服务端发布产物 + `entrypoint.sh` 在 `aspnet:10.0` 上组装；`moke-purplemagic:local` 由 Go 编译的 `PlayerGateway / GMService / GMIndex` + GM 工作台 `dist` 在 `debian:bookworm-slim` 上组装；其余三个为官方原镜像。`docker save` 后用 gzip 压成 `images/moke-images.tar.gz`。

> 注：可选的高并发组队中继 sidecar（Rust 版，`party-relay` profile）未打进镜像，默认 `InProcess` 组队模式不受影响。

---

## 十、免责

仅供学习与研究使用。请使用你合法持有的客户端与资源文件；因使用产生的账号、数据、法律风险由使用者自行承担。公开版本免费，**任何向你收费、倒卖本端的行为都与本项目无关**。
