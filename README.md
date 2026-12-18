<div align="center">

# 墨客一键端 · 开源公开版

**DNF 95 级（S5A9）· 一键部署**

![Release](https://img.shields.io/github/v/release/MickeyJio/moke-onestep?style=flat-square&color=9a7b2f&label=release)
![License](https://img.shields.io/badge/license-GPL--3.0-2f6f9f?style=flat-square)
![Platform](https://img.shields.io/badge/platform-Linux%20x86__64-2b2b2b?style=flat-square)
![Size](https://img.shields.io/badge/size-380%20MB-9a7b2f?style=flat-square)

**公开版本，请勿相信倒卖和收费开服**

墨客一键端 · 交流群 **962520537**

</div>

---

## 快速开始

**一个文件，三行命令：下载 → 授权 → 运行。**

```bash
curl -fL https://github.com/MickeyJio/moke-onestep/releases/download/v1.2.0/moke -o moke
chmod +x moke
./moke
```

> 文件约 **380 MB**：安装器 + 成品部署包 + 5 个镜像的离线 tar.gz，全部内嵌在单个 `moke` 里。运行即自动解压、自动 `docker load`，不联网拉源码、不拉镜像、不在本机构建。

| 步骤 | 命令 | 说明 |
| :--: | --- | --- |
| 1 | `curl -fL ... -o moke` | 下载单文件 `moke` |
| 2 | `chmod +x moke` | 赋予执行权限 |
| 3 | `./moke` | 进入菜单，选 `1` 一键安装 |

---

## 致谢

感谢 **@仙人王富贵团队** 开源服务端代码，感谢 **@袜子不干子团队** 开源登录器和 GM 后台。支持开源奉献，爱在你我他！

| 来源 | 地址 |
| --- | --- |
| 王富贵服务端源 | <https://gitgud.io/licocon/servers5a9> |
| 袜子登录器源 | <https://github.com/Cec1c/PurpleMagic> |

---

## 一、运行演示

```text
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

## 二、搭建前置条件

| 项目 | 要求 |
| --- | --- |
| 服务器 / 虚拟机 | Linux x86_64，建议至少 4 核、4 GB 内存、30 GB 以上磁盘，root 或 sudo |
| `Script.pvf` | 本包不附带任何客户端、PVF、美术资源；放到 `/opt/moke-onestep/runtime/resources/Script.pvf`，与客户端必须匹配 |
| Docker / Compose | 机器未装 Docker 时，`install` 会联网安装 docker 软件包；镜像本身全部来自内嵌的离线包，不从任何镜像源拉取 |

> [!NOTE]
> 机器还没装 Docker 且完全断网时，请先离线装好 Docker Engine + Compose 插件。

---

## 三、常用操作

| 命令 | 作用 |
| --- | --- |
| `./moke install` | 解压 + 加载镜像 + 一键装 |
| `./moke extract` | 只解压，不动其他 |
| `./moke status` | 容器状态 |
| `./moke logs` | 实时日志 |
| `./moke ip` | 重识 IP 并刷新配置、重建证书 |
| `./moke doctor` | 环境自检（IP / 内存 / swap / PVF / Docker / 证书） |
| `./moke token` | 查看 GM Token |
| `./moke uninstall` | 停服务，可选删除安装目录 |

**常用技巧**

- **换 PVF**：替换 `runtime/resources/Script.pvf` 后重跑 `./moke install`（SHA256 变了会重渲染配置）。
- **改安装目录**：`MOKE_HOME=/data/moke ./moke install`。
- **重来一次**：`./moke` 菜单选 `r`，只覆盖程序文件，数据与 PVF 保留。

---

## 四、说明

本一键端只做**部署编排与成品打包**。业务代码原样来自上述两个 GPL-3.0 项目，未做闭源改动。品牌名、主题配色、公告文案替换不改变许可义务；再分发时请一并保留 GPL-3.0 授权与源码获取方式。

> [!WARNING]
> 本包**不包含**任何商业端的加密载荷、破解补丁、付费脚本或他人私有组件。

---

## 五、免责

> 仅供学习与研究使用。请使用你合法持有的客户端与资源文件；因使用产生的账号、数据、法律风险由使用者自行承担。
>
> 公开版本免费，**任何向你收费、倒卖本端的行为都与本项目无关**。

---

<div align="center">

**墨客一键端** · 交流群 962520537

</div>