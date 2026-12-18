sopbook（GitHub 规范化交付规范集）
Copyright © 2026 ntars
Licensed under MIT (SPDX: MIT)

本仓库的规范文档、CLI、MCP 服务器、Skill 与专家包全部采用 MIT 许可证，
全文见 LICENSE。

项目名称、图标与商标不随代码授权。


第三方组件清单
==============

本仓库无第三方运行时依赖。

  - CLI（cli/）：仅使用 Python 标准库
    argparse、json、os、re、shutil、sys、pathlib。
  - MCP 服务器（mcp/server.py）：仅使用 Python 标准库，
    通过 stdio 传输 JSON-RPC 2.0，不引入任何 MCP SDK。
  - CI（.github/workflows/ci.yml）：仅使用 actions/checkout@v4 与
    actions/setup-python@v5 两个官方 Action，均为 MIT 许可，不写入仓库。
  - 文档（locales/）：纯 Markdown，无外部模板或素材。

最低支持 Python 3.8；CI 矩阵覆盖 3.8、3.10、3.12、3.13。


素材与数据来源声明
==================

  - 中英双语的规范正文由本仓库自行撰写，非翻译自任何第三方文档。
  - README模板调研报告（locales/*/README模板调研报告.md）中引用的
    头部开源项目 README 仅作为公开可查的调研对象被描述与比较，
    未复制其正文内容。引用链接指向各自原始仓库。
  - 徽章：GitHub Actions 徽章由 GitHub 生成，状态与许可证徽章由
    shields.io 生成。两者均为指向外部服务的图片链接，不包含在本仓库内。
  - 项目头像（expert/avatars/expert.png）为本仓库自制素材。


免责声明
========

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.

规范内容按「现状」提供参考，不构成法律意见或专业咨询。使用前应自行评估
适用性并验证结果。中文免责声明见 locales/zh-CN/免责声明.md，英文版见
locales/en-US/disclaimer.md。


修改声明
========

本仓库不包含任何第三方代码，故无第三方代码修改声明。

若将来引入第三方代码或依赖，须在此逐项登记：组件名、版本、许可证、
SPDX 标识符、用途、是否分发、修改位置与内容。


待确认事项
==========

无。
