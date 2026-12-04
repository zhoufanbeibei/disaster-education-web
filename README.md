# “智”解防灾密码 · AI 防灾科普交互网站

这是一个面向公众防灾教育的多页面交互网站。项目把专题知识、章节学习、知识测试、情境决策、电子绘本、科普视频和 AI 辅助问答放在同一条浏览路径中。

项目负责人负责网站整体开发，团队共同完成科普内容和视觉素材。公开仓库保留完整页面结构与配套素材，AI 服务凭据改为本地环境变量。

## 用户可以做什么

- 浏览地震、洪水、山火和自然灾害专题。
- 阅读章节式知识库和配套图文内容。
- 通过四套专题测试检查学习结果。
- 在情境游戏中选择避险行动并查看后果。
- 浏览电子绘本和科普视频。
- 配置 AI 服务后获得答疑和个性化防灾方案。

## 页面

| 页面 | 文件 | 作用 |
| --- | --- | --- |
| 首页 | index.html | 网站入口和模块导航 |
| AI 对话 | ai-chat.html | 数字人或 AI 对话入口 |
| 智能预防 | generate.html | 生成防灾建议 |
| 知识学习 | learn.html | 专题章节和知识内容 |
| 科普视频 | video.html | 视频内容展示 |
| 电子绘本 | picture_book.html | 图文绘本阅读 |
| 情境游戏 | game_v1.html | 选择避险行为并查看结果 |
| 专题测试 | konwledge_base/、test base/ | 四套知识库与测试页面 |

## 技术栈

HTML、CSS、JavaScript、Vue、Axios、Marked，以及可选的阿里云 DashScope 应用接口。

## 本地运行

~~~bash
python serve.py
~~~

打开 http://127.0.0.1:8000/。学习、测试、绘本、视频和情境游戏可以直接浏览。

如需启用 AI 页面，在启动服务前配置 DASHSCOPE_API_KEY、DASHSCOPE_GAME_APP_ID、DASHSCOPE_PLAN_APP_ID 和可选的 AVATAR_EMBED_URL。serve.py 只监听 127.0.0.1:8000，通过本地代理调用外部 AI 服务，公开仓库没有共享密钥。

## 目录

~~~text
index.html                 网站首页
learn.html                 知识学习页面
game_v1.html               情境决策游戏
konwledge_base/            四个专题知识库
test base/                 四个专题测试
images/                    页面和游戏素材
picture_book/              电子绘本资源
videos/                    本地科普视频
serve.py                   本地静态服务与 AI 代理
~~~

![知识学习页](screens/view-6-1.jpg)
![情境游戏页](screens/view-7-1.jpg)
![互动细节](screens/view-7-3.jpg)

