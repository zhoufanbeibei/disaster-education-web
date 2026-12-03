# 智解防灾密码 · AI 防灾科普交互网站

本人担任项目负责人，负责网站整体开发，团队共同完成科普内容和视觉素材。

学习者可以先阅读专题知识，再完成随机抽题，在情境游戏中选择避险行动并查看后果。项目还接入了阿里云大模型与智能体 API，提供答疑和个性化建议。题库覆盖四个专题、105 道题。

## 本地运行

在仓库根目录运行 python serve.py，打开 http://127.0.0.1:8000/ 。基本学习、题库和游戏可直接浏览，部分页面引用外部 CDN。AI 调用由本地服务读取 DASHSCOPE_API_KEY、DASHSCOPE_GAME_APP_ID、DASHSCOPE_PLAN_APP_ID；数字人页面读取 AVATAR_EMBED_URL。公开演示不提供共享密钥。

技术栈为 HTML、CSS、JavaScript。本仓库包含网站入口、情境游戏、学习章节、四套测试、电子绘本、视频及对应素材。

![项目界面](screens/view-6-1.jpg)

![项目界面](screens/view-7-1.jpg)

![项目界面](screens/view-7-2.jpg)

![项目界面](screens/view-7-3.jpg)

![项目界面](screens/view-7-4.jpg)