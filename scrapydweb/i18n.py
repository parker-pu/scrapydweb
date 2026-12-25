# coding: utf-8
"""Web UI localization for ScrapydWeb.

Set ``LANGUAGE = 'zh'`` in scrapydweb_settings_v11.py to enable the
Simplified Chinese UI, or leave it as ``'en'`` for the original English UI.
"""
import html as html_lib
from html.parser import HTMLParser
import re


SUPPORTED_LANGUAGES = ('en', 'zh')
LANGUAGE_COOKIE = 'SCRAPYDWEB_LANGUAGE'
SKIP_TAGS = {'script', 'style', 'pre', 'code', 'textarea'}


# English text rendered by templates -> Simplified Chinese.
RAW_TRANSLATIONS = {
    # Base / navigation
    'Overview': '概览',
    'Dashboard': '仪表盘',
    'Operations': '操作',
    'Files': '文件',
    'Utilities': '工具',
    'System': '系统',
    'Servers': '服务器',
    'Timer Tasks': '定时任务',
    'Timer tasks': '定时任务',
    'Timer Task': '定时任务',
    'Node Reports': '节点报告',
    'Cluster Reports': '集群报告',
    'Jobs': '任务',
    'Deploy Project': '部署项目',
    'Run Spider': '运行爬虫',
    'Projects': '项目',
    'Logs': '日志',
    'Items': '数据条数',
    'Send Text': '发送消息',
    'Parse Log': '解析日志',
    'Settings': '设置',
    'Mobile UI': '移动端界面',
    'Logout': '退出登录',
    'skip unselected nodes in the Servers page': '在服务器页面跳过未选择的节点',
    'None of the nodes are selected in the Servers page': '服务器页面中未选择任何节点',
    'None of the nodes are selected, continue?': '未选择任何节点，是否继续？',
    'Fail to read window.localStorage': '读取 window.localStorage 失败',
    'Reaching the first node': '已到达第一个节点',
    'Reaching the final node': '已到达最后一个节点',
    'Reaching the first selected node': '已到达第一个已选节点',
    'Reaching the final selected node': '已到达最后一个已选节点',

    # Common labels
    'Action': '操作',
    'Status': '状态',
    'Project': '项目',
    'project': '项目',
    'SPIDER': '爬虫',
    'Spider': '爬虫',
    'spider': '爬虫',
    'Spiders': '爬虫',
    'Version': '版本',
    'version': '版本',
    'Job': '任务',
    'job': '任务',
    'Jobid': '任务 ID',
    'jobid': '任务 ID',
    'Pages': '页数',
    'Runtime': '运行时长',
    'runtime': '运行时长',
    'Start': '开始',
    'Finish': '结束',
    'PID': 'PID',
    'Source': '源码',
    'Index': '索引',
    'Stats': '统计',
    'Log': '日志',
    'Logs': '日志',
    'Tasks': '任务',
    'Details': '详情',
    'details': '详情',
    'Tip': '提示',
    'Error': '错误',
    'Back': '返回',
    'Go back': '返回',
    'Select': '选择',
    'Select File': '选择文件',
    'Select a job': '选择任务',
    'Select a node': '选择节点',
    'Select a project': '选择项目',
    'Select a project first': '请先选择项目',
    'Select a spider': '选择爬虫',
    'Select a version': '选择版本',
    'Select at least one node': '请至少选择一个节点',
    'Select nodes': '选择节点',
    'CheckAll / UncheckAll': '全选 / 取消全选',
    'invert selection': '反选',
    'Delete': '删除',
    'Delete Project': '删除项目',
    'Delete Version': '删除版本',
    'Edit': '编辑',
    'Cancel': '取消',
    'Stop': '停止',
    'Forcestop': '强制停止',
    'Kill PID': '终止进程',
    'Fire': '立即执行',
    'Upload file': '上传文件',
    'Upload a compressed file (from any host)': '上传压缩包（来自任意主机）',
    'Upload an egg file (from any host)': '上传 egg 文件（来自任意主机）',
    'Upload a scrapy logfile to parse.': '上传 Scrapy 日志文件进行解析。',
    'Auto packaging': '自动打包',
    'Auto packaging (projects stored in the ScrapydWeb host)': '自动打包（项目存放在 ScrapydWeb 主机上）',
    'Package & Deploy': '打包并部署',
    'Check CMD': '检查命令',
    'Check current node only': '仅检查当前节点',
    'Check out': '查看',
    'Sync from Servers page': '从服务器页面同步',
    'Select at least one node': '请至少选择一个节点',
    'List Spiders': '查看爬虫列表',
    'View log': '查看日志',
    'Head': '头部',
    'Tail': '尾部',
    'Click to refresh': '点击刷新',
    'Press to refresh': '点击刷新',
    'Redirecting to': '正在跳转到',
    'Parsed': '已解析',
    'Parsed by ': '解析者：',
    'loading...': '加载中...',
    'in 3 seconds...': '3 秒后...',
    'type to filter': '输入内容筛选',
    'select a column to filter': '选择要筛选的列',
    'Select a log or txt file': '请选择 log 或 txt 文件',
    'Select a log or txt file first': '请先选择 log 或 txt 文件',
    'select a file to upload': '请选择要上传的文件',
    'a log or txt file': 'log 或 txt 文件',
    'support file type: egg, zip, and tar.gz': '支持文件类型：egg、zip 和 tar.gz',
    'Select a log or txt file': '请选择 log 或 txt 文件',
    'File': '文件',
    'file': '文件',
    'folder': '文件夹',
    'custom': '自定义',
    'Help': '帮助',
    'HELP': '帮助',
    'history': '历史',
    'user settings': '用户设置',
    'triggers': '触发器',
    'timezone': '时区',
    'setting': '设置',
    'and': '和',
    'Total': '总计',
    'total': '总计',
    'Prev state': '上一状态',
    'Result #': '结果 #',
    'Task #': '任务 #',
    'Cached version': '缓存版本',
    'Realtime version': '实时版本',
    'Debug': '调试',
    'DEBUG': '调试',
    'mobileui': '移动端',

    # Reports / charts
    'Analysis': '分析',
    'Categories': '分类',
    'Charts': '图表',
    'Classic View': '经典视图',
    'Database View': '数据库视图',
    'Desktop version': '桌面版',
    'Log analysis': '日志分析',
    'Log categorization': '日志分类',
    'Progress visualization': '进度可视化',
    'Monitor & Alert': '监控与告警',
    'Page Display': '分页显示',
    'Restyle table': '重排表格',
    'Fetch remaining reports': '获取剩余报告',
    'View log': '查看日志',
    'Directory listing for ////': '目录列表：',
    'Reports of ////': '报告：',
    'No projects found. Go to': '未找到项目。前往',
    'No projects found. Check out the Projects page.': '未找到项目。请查看项目页面。',
    'Select a project first': '请先选择项目',

    # Scrapyd API descriptions
    'Get the list of jobs of all projects after Scrapyd server started.': '获取 Scrapyd 服务器启动后所有项目的任务列表。',
    'Get the list of jobs of all projects in database.': '获取数据库中所有项目的任务列表。',
    'Get the list of projects uploaded to this Scrapy server.': '获取上传到该 Scrapy 服务器的项目列表。',
    'Get the list of timer tasks.': '获取定时任务列表。',
    'Get the reports of running and finished jobs of all projects after Scrapyd server started.': '获取 Scrapyd 服务器启动后所有项目运行中和已完成任务的报告。',
    'Add a version to a project, creating the project if it doesn\'t exist.': '为项目添加版本，如果项目不存在则创建项目。',
    'Deploying your project involves packaging it and uploading the egg file to Scrapyd. (See': '部署项目需要先打包，并将 egg 文件上传到 Scrapyd。（参见',
    'Schedule a spider run (also known as a job), returning the job id.': '调度运行爬虫（也称为任务），返回任务 ID。',
    'Multinode Delete Project': '多节点删除项目',
    'Multinode Delete Version': '多节点删除版本',
    'Multinode Deploy Project': '多节点部署项目',
    'Multinode Get Reports': '多节点获取报告',
    'Multinode List Projects': '多节点查看项目列表',
    'Multinode List Running Jobs': '多节点查看运行中任务',
    'Multinode List Spiders': '多节点查看爬虫列表',
    'Multinode List Stats': '多节点查看统计',
    'Multinode List Versions': '多节点查看版本列表',
    'Multinode Run Spider': '多节点运行爬虫',
    'Multinode Stop Job': '多节点停止任务',
    'Scrapyd addversion.json': 'Scrapyd addversion.json',
    'Scrapyd server': 'Scrapyd 服务器',
    'Node Name': '节点名称',
    'Node name': '节点名称',
    'Servers &raquo; Get Reports': '服务器 » 获取报告',
    'Servers &raquo; Run Spider': '服务器 » 运行爬虫',
    'To select nodes in the Servers page &raquo;': '若要选择节点，请到服务器页面 »',
    'Check out the log of ScrapydWeb.': '请查看 ScrapydWeb 的日志。',
    'No file selected': '未选择文件',
    'Filename not found': '未找到文件',
    'Start to deploy project on remaining nodes?': '是否在剩余节点上开始部署项目？',
    'Start to execute command on multinodes?': '是否在多节点上执行命令？',
    'Start to run spider on remaining nodes?': '是否在剩余节点上运行爬虫？',
    'Skip pending job: ': '跳过等待中的任务：',
    'Status / List info': '状态 / 列表信息',

    # Deploy / Parse steps
    'Step 0: execute the "pip install scrapyd-client" command': '步骤 0：执行 "pip install scrapyd-client" 命令',
    'Step 1: Try to reproduce this behavior. &raquo;': '步骤 1：尝试复现该问题。»',
    'Step 1: cd into your project\'s root, then execute the "scrapyd-deploy --build-egg projectname.egg" command': '步骤 1：进入项目根目录，然后执行 "scrapyd-deploy --build-egg projectname.egg" 命令',
    'Step 1: compress your project folder into an archive file (.zip) with an archiving software or via the tar command:': '步骤 1：使用压缩软件或 tar 命令将项目文件夹压缩为归档文件（.zip）：',
    'Step 1: set up the SCRAPY_PROJECTS_DIR option for locating projects before starting up ScrapydWeb': '步骤 1：启动 ScrapydWeb 前先配置 SCRAPY_PROJECTS_DIR 选项以定位项目',
    'Step 2: If reproducible, click to copy the table into Markdown.': '步骤 2：如果可以复现，请点击将表格复制为 Markdown。',
    'Step 2: select any project found in SCRAPY_PROJECTS_DIR to deploy via this page': '步骤 2：在此页面选择 SCRAPY_PROJECTS_DIR 中找到的任意项目进行部署',
    'Step 2: upload the built egg file via this page': '步骤 2：在此页面选择打包好的 egg 文件上传',
    'Step 2: upload the compressed file via this page': '步骤 2：在此页面上传压缩文件',
    'Step 3: Report the bug with the info copied. &raquo;': '步骤 3：使用复制出的信息提交 Bug。»',
    '$ tar -czvf projectname.tar.gz /path/to/your/projectname': '$ tar -czvf projectname.tar.gz /path/to/your/projectname',
    "Click the 'Check CMD' button below to preview": '点击下方“检查命令”按钮预览',
    "Click the 'Check CMD' button first": '请先点击“检查命令”按钮',

    # 500 page
    '500 (INTERNAL SERVER ERROR)': '500（服务器内部错误）',
    'Oops! Something went wrong.': '哎呀！出错了。',
    'What To Do Next:': '接下来该做什么：',
    'Request URL': '请求 URL',
    'Traceback': '错误堆栈',
    'Request Method': '请求方法',
    'Request Args': '请求参数',
    'Form Data': '表单数据',
    'Files Data': '文件数据',
    'Request Referer': '请求来源',
    'Scrapyd servers amount': 'Scrapyd 服务器数量',
    'OS': '操作系统',
    'Python': 'Python',
    'LogParser': 'LogParser',
    'Scrapy': 'Scrapy',
    'Scrapyd': 'Scrapyd',
    'ScrapydWeb': 'ScrapydWeb',

    # Schedule / task form
    'Add Task': '添加任务',
    'Add Task & Fire Right Now': '添加任务并立即执行',
    'Add Task & Pause It': '添加任务并暂停',
    'add a timer task': '添加定时任务',
    'add': '添加',
    'click to fire the task right now': '点击立即执行任务',
    'click to update or copy the task': '点击更新或复制任务',
    'click to disableenable the scheduler for timer tasks': '点击启用/禁用定时任务调度器',
    'click to delete the task and its results': '点击删除任务及其结果',
    'click to pause the task': '点击暂停任务',
    'click to resume the task': '点击恢复任务',
    'click to stop the task forever': '点击永久停止任务',
    'check out added tasks and exception log': '查看已添加任务及异常日志',
    'check out the history of running spiders': '查看运行爬虫的历史记录',
    'check out results of the task': '查看任务结果',
    'alert switcher': '告警开关',
    'alert working time': '告警生效时间',
    'The job id used to identify the job': '用于标识任务的 job id',
    'Textual description of the task (optional)': '任务文本描述（可选）',
    'The default User-Agent for crawling': '爬取时默认的 User-Agent',
    'Whether to enable cookies middleware': '是否启用 cookies 中间件',
    'Whether to respect robots.txt policies': '是否遵守 robots.txt 策略',
    'Scrapy settings': 'Scrapy 设置',
    'Scrapy spider-arguments': 'Scrapy 爬虫参数',
    'user settings': '用户设置',
    'default: the latest version': '默认：最新版本',
    'Execute task by random delay of [-N, +N] secs;': '任务执行随机延迟 [-N, +N] 秒；',
    'Execute task by random delay of [-N, +N] secs; Defaults to 0': '任务执行随机延迟 [-N, +N] 秒；默认为 0',
    'Max concurrently running instances of this task;': '此任务的最大并发运行实例数；',
    'Max concurrently running instances of this task; Defaults to 1': '此任务的最大并发运行实例数；默认为 1',
    'Max tolerance of delay for misfired task;': '错过触发时间的任务的最大容忍延迟；',
    'Max tolerance of delay for misfired task; Defaults to 600 secs': '错过触发时间的任务的最大容忍延迟；默认为 600 秒',
    '0-23; Defaults to * for any hour': '0-23；默认为 * 表示任意小时',
    '0-59; Defaults to 0 instead of *': '0-59；默认为 0 而不是 *',
    '0-59; Defaults to 0 instead of *; Caution with value *': '0-59；默认为 0 而不是 *；使用 * 时需谨慎',
    '1-12; Defaults to * for any month': '1-12；默认为 * 表示任意月份',
    '1-31; Defaults to * for any day': '1-31；默认为 * 表示任意日期',
    '1-53; Defaults to * for any week': '1-53；默认为 * 表示任意周',
    '4-digit year, e.g. 2019;': '4 位年份，例如 2019；',
    '4-digit year, e.g. 2019; Defaults to * for any year': '4 位年份，例如 2019；默认为 * 表示任意年份',
    'Defaults to * for any day;': '默认为 * 表示任意日期；',
    'Defaults to * for any hour;': '默认为 * 表示任意小时；',
    'Defaults to * for any month;': '默认为 * 表示任意月份；',
    'Defaults to * for any week;': '默认为 * 表示任意周；',
    'Defaults to * for any year': '默认为 * 表示任意年份',
    'Defaults to 0 in Scrapy': 'Scrapy 中默认为 0',
    'Defaults to 0;': '默认为 0；',
    'Defaults to 16 in Scrapy': 'Scrapy 中默认为 16',
    'Defaults to 1;': '默认为 1；',
    'Defaults to 600 secs;': '默认为 600 秒；',
    'ISO week (1-53);': 'ISO 周（1-53）；',
    'day (1-31);': '日（1-31）；',
    'hour (0-23);': '小时（0-23）；',
    'minute (0-59);': '分钟（0-59）；',
    'month (1-12);': '月（1-12）；',
    'second (0-59);': '秒（0-59）；',
    'optional (inclusive)': '可选（包含）',
    'multiple select or leave blank for *': '可多选，留空表示 *',
    'e.g. */10 to fire every 10 mins': '例如 */10 表示每 10 分钟触发一次',
    'e.g. 1,6-8 equals to 1,6,7,8': '例如 1,6-8 等价于 1,6,7,8',
    'e.g. 9,17,8-20/4 equals to 8,9,12,16,17,20': '例如 9,17,8-20/4 等价于 8,9,12,16,17,20',
    'Can be `1st mon` or `last sun` of the month': '可以是每月的 `1st mon` 或 `last sun`',
    'To get the local timezone of your host,': '要获取主机的本地时区，',
    'To get the local': '要获取本地',
    'of your host:': '主机的：',
    "run command 'pip install tzlocal' first,": "请先运行命令 'pip install tzlocal'，",
    'then execute `from tzlocal import get_localzone; print(get_localzone())`':
        '然后执行 `from tzlocal import get_localzone; print(get_localzone())`',
    '$ pip install tzlocal from tzlocal import get_localzone print(get_localzone())':
        '$ pip install tzlocal\nfrom tzlocal import get_localzone\nprint(get_localzone())',
    'Note that the': '注意',
    'Also note that the': '另外注意',
    'Keep in mind that the': '请记住',
    'limit would become invalid if you select the': '如果选择了',
    'would be saved as None if it\'s set to 0, which means that the scheduler would reschedule the misfired task no matter how long it has been missed.':
        '设为 0 时会保存为 None，表示无论错过多久，调度器都会重新调度错过的任务。',
    'to 1 to ignore any misfired task missed by more than 1 second.': '设为 1 以忽略错过超过 1 秒的任务。',
    'to fire the task right now.': '立即执行任务。',
    'with another project name or': '改用其他项目名称，或',
    'the project name is required': '项目名称不能为空',
    'the project version is required': '项目版本不能为空',
    'project is required': '项目名称不能为空',
    'spider is required': '爬虫名称不能为空',
    'version is required': '版本不能为空',
    'the project name': '项目名称',
    'the project name (optional)': '项目名称（可选）',
    'the project version': '项目版本',
    'the spider name': '爬虫名称',
    'the spider name (optional)': '爬虫名称（可选）',
    'the job id': '任务 ID',
    'the task is being executed': '任务正在执行中',
    'Check out the log of ScrapydWeb.': '请查看 ScrapydWeb 的日志。',
    "(.Check out the log of ScrapydWeb.)": '（请查看 ScrapydWeb 的日志。）',
    'Click to refresh': '点击刷新',
    'Parsed by ': '解析者：',
    'See details below': '详见下方',
    'All Columns': '全部列',
    'Simply rotate your screen to get the table restyled. Force restyle anyway?':
        '旋转屏幕即可重排表格，仍要强制重排吗？',
    'Your browser is not supported, please use Google Chrome.': '当前浏览器不受支持，请使用 Google Chrome。',
    'It\'s recommended to use Google Chrome for a better experience.': '建议使用 Google Chrome 以获得更好的体验。',
    'Force unclean shutdown?': '强制关闭？',
    'Mobile device detected, switch to mobile UI?': '检测到移动设备，是否切换到移动端界面？',
    'Would you like to STAR and help improve ScrapydWeb?': '是否给 ScrapydWeb 点个 Star 支持一下？',
    'window.localStorage is not available': 'window.localStorage 不可用',
    'My ip': '我的 IP',
    'Options': '选项',
    'New': '新建',
    'Confirm': '确认',
    'Yes': '是',
    'No': '否',
    'OK': '确定',
    'Save': '保存',
    'Sync': '同步',
    'Refresh': '刷新',
    'Reload': '重新加载',
    'Close': '关闭',

    # Page titles
    'jobs': '任务',
    'logs': '日志',
    'projects': '项目',
    'run spider': '运行爬虫',
    'deploy project': '部署项目',
    'servers': '服务器',
    'timer tasks': '定时任务',
    'settings': '设置',
    'send text': '发送消息',
    'log parser': '日志解析',
    'stats': '统计',
    'node reports': '节点报告',
    'cluster reports': '集群报告',
    'parse log': '解析日志',
    'deploy project - ScrapydWeb': '部署项目 - ScrapydWeb',
    'jobs - ScrapydWeb': '任务 - ScrapydWeb',
    'logs - ScrapydWeb': '日志 - ScrapydWeb',
    'projects - ScrapydWeb': '项目 - ScrapydWeb',
    'run spider - ScrapydWeb': '运行爬虫 - ScrapydWeb',
    'servers - ScrapydWeb': '服务器 - ScrapydWeb',
    'timer tasks - ScrapydWeb': '定时任务 - ScrapydWeb',
    'settings - ScrapydWeb': '设置 - ScrapydWeb',
    'send text - ScrapydWeb': '发送消息 - ScrapydWeb',
    'log parser - ScrapydWeb': '日志解析 - ScrapydWeb',
    'stats - ScrapydWeb': '统计 - ScrapydWeb',
    'error 500 - ScrapydWeb': '错误 500 - ScrapydWeb',

    # Additional UI text
    'Forward': '转发',
    'Send text via': '发送方式',
    '(click to test)': '（点击测试）',
    'click to test': '点击测试',
    'displayed': '已显示',
    'selected': '已选择',
    'ENABLED': '已启用',
    'DISABLED': '已禁用',
    'Otherwise, just set': '否则只需设置',
    'Defaults to 0 instead of *;': '默认为 0 而不是 *；',
    'Caution with value *': '使用值 * 时需谨慎',
    'Set \'ENABLE_AUTH = True\' to enable basic auth for web UI': "设置 'ENABLE_AUTH = True' 以启用 Web 界面 Basic 认证",
    'Set \'ENABLE_MONITOR = True\' to enable the monitor feature': "设置 'ENABLE_MONITOR = True' 以启用监控功能",
    'Monitor and control all of your Scrapyd servers.': '监控和管理所有 Scrapyd 服务器。',
    'email sender & recipients': '邮件发件人与收件人',
    'email smtp settings': '邮件 SMTP 设置',
    'poll interval': '轮询间隔',
    'Python version:': 'Python 版本：',
    ') You can do this manually, but the easiest way is to use the scrapyd-deploy tool. (See':
        '）你可以手动操作，但最简单的方式是使用 scrapyd-deploy 工具。（参见',
    ') And setting the version arbitrarily may cause the scrapyd API \'listversions\' to raise error like "builtins.TypeError: \'<\' not supported between instances of \'str\' and \'int\'".':
        '）另外，随意设置版本可能导致 scrapyd API \'listversions\' 抛出类似 "builtins.TypeError: \'<\' not supported between instances of \'str\' and \'int\'" 的错误。',
    'ScrapydWeb - mobileui': 'ScrapydWeb - 移动端',
    'ScrapydWeb version:': 'ScrapydWeb 版本：',
    'search': '搜索',
    'filter': '筛选',

    # Table headers / labels
    'Actions': '操作',
    'action': '操作',
    'Content type': '内容类型',
    'Critical': '严重',
    'curl command': 'curl 命令',
    'Encoding': '编码',
    'Execute time': '执行时间',
    'Fail count': '失败次数',
    'False: may run more than once in succession': '否：可能会连续运行多次',
    'Filename': '文件名',
    'Finished': '已完成',
    'Get Reports': '获取报告',
    'Group': '分组',
    'Hostname': '主机名',
    'Ignore': '忽略',
    'Job results': '任务结果',
    'Last modified': '最后修改时间',
    'Links': '链接',
    'List Projects': '查看项目列表',
    'List Running Jobs': '查看运行中任务',
    'List Stats': '查看统计',
    'List Versions': '查看版本列表',
    'name': '名称',
    'Name': '名称',
    'Next run time': '下次运行时间',
    'Node': '节点',
    'Pass count': '成功次数',
    'Pending': '等待中',
    'Prev run result': '上次运行结果',
    'Reason': '原因',
    'Redirect': '重定向',
    'Result': '结果',
    'Retry': '重试',
    'Run time': '运行时间',
    'Running': '运行中',
    'Save as a new task': '保存为新任务',
    'Selected': '已选择',
    'Server': '服务器',
    'show more timer settings': '显示更多定时器设置',
    'Size': '大小',
    'Status code': '状态码',
    'Stop Job': '停止任务',
    'Task results': '任务结果',
    'True: default, recommended': '是：默认，推荐',
    'Update time': '更新时间',
    'Warning': '警告',
    'target': '目标',
    'settings & arguments': '设置与参数',
    'timer task': '定时任务',
    'timer task results': '定时任务结果',
    'timer task job results': '定时任务结果详情',
    'timer task results with job': '含任务的定时任务结果',
    'No projects found': '未找到项目',
    'Select a project first...': '请先选择项目...',
    'Select a version first...': '请先选择版本...',
    'day': '日',
    'hour': '小时',
    'minute': '分钟',
    'month': '月',
    'second': '秒',
    'week': '周',
    'year': '年',

    # Help / API docs (short forms)
    '(string, required) - the project name': '（字符串，必填）- 项目名称',
    '(string, required) - the spider name': '（字符串，必填）- 爬虫名称',
    '(string, optional) - a job id used to identify the job, overrides the default generated UUID':
        '（字符串，可选）- 用于标识任务的 job id，会覆盖默认生成的 UUID',
    '(string, optional) - the version of the project to use, default: the latest version':
        '（字符串，可选）- 要使用的项目版本，默认：最新版本',
    '(string, optional) - a Scrapy setting to use when running the spider. (See':
        '（字符串，可选）- 运行爬虫时使用的 Scrapy 设置。（参见',
    'any other parameter is passed as spider argument. (See': '其他任意参数都会作为爬虫参数传入。（参见',
    'Note: Scrapyd uses the distutils LooseVersion to interpret the version numbers you provide. (See':
        '注意：Scrapyd 使用 distutils LooseVersion 解释你提供的版本号。（参见',
    'Defaults to 0;': '默认为 0；',
    'See apscheduler.readthedocs.io/en/latest/userguide.html#limiting-the-number-of-concurrently-executing-instances-of-a-job':
        '参见 apscheduler.readthedocs.io/en/latest/userguide.html#limiting-the-number-of-concurrently-executing-instances-of-a-job',
    'See apscheduler.readthedocs.io/en/latest/userguide.html#missed-job-executions-and-coalescing':
        '参见 apscheduler.readthedocs.io/en/latest/userguide.html#missed-job-executions-and-coalescing',
    "Search 'jitter' in apscheduler.readthedocs.io/en/latest/modules/triggers/cron.html":
        "在 apscheduler.readthedocs.io/en/latest/modules/triggers/cron.html 中搜索 'jitter'",
    'for more info.': '了解更多信息。',
    'and': '和',
    'of': '的',

    # Tooltips / labels / backend messages
    'deploy a project or add a version': '部署项目或添加版本',
    'manage existing projects and versions': '管理已有项目和版本',
    'schedule a spider run': '调度运行爬虫',
    'switch to database view': '切换到数据库视图',
    'switch to non-database view': '切换到非数据库视图',
    'more timer settings': '更多定时器设置',
    "Set 'ENABLE_LOGPARSER = True' to run LogParser as a subprocess at startup":
        "设置 'ENABLE_LOGPARSER = True' 以在启动时作为子进程运行 LogParser",
    'Please restart ScrapydWeb to work around this occasional bug!': '请重启 ScrapydWeb 以规避此偶发问题！',
    "It's recommended to check out the latest log via: the Stats page >> View log >> Tail":
        '建议通过以下路径查看最新日志：统计页面 >> 查看日志 >> 尾部',
    'None of your SCRAPYD_SERVERS could be connected.': '无法连接 SCRAPYD_SERVERS 中的任何服务器。',
    'Reload this page several seconds later to check out the fire result.': '请几秒后刷新页面查看立即执行的结果。',
    "Fail to send email. Modify the email settings above or set 'ENABLE_EMAIL_ALERT = False'":
        "发送邮件失败。请修改上方邮件设置，或将 'ENABLE_EMAIL_ALERT' 设为 False",
    "In order to automatically run LogParser at startup, you have to set up the LOCAL_SCRAPYD_LOGS_DIR option first.\nOtherwise, set 'ENABLE_LOGPARSER = False' if you are not running any Scrapyd service on the current ScrapydWeb host.\nNote that you can run the LogParser service separately via command 'logparser' as you like.":
        "要在启动时自动运行 LogParser，必须先配置 LOCAL_SCRAPYD_LOGS_DIR 选项。\n如果当前 ScrapydWeb 主机上没有运行 Scrapyd 服务，请设置 'ENABLE_LOGPARSER = False'。\n注意，也可以按需通过命令 'logparser' 单独运行 LogParser 服务。",
    "The LOCAL_SCRAPYD_SERVER option must be set up since you have added multiple Scrapyd servers and set up the LOCAL_SCRAPYD_LOGS_DIR option.\nOtherwise, just set LOCAL_SCRAPYD_LOGS_DIR to ''":
        "由于添加了多个 Scrapyd 服务器并配置了 LOCAL_SCRAPYD_LOGS_DIR 选项，必须设置 LOCAL_SCRAPYD_SERVER。\n否则只需将 LOCAL_SCRAPYD_LOGS_DIR 设为 ''。",
    'Click the DISABLED button to enable the scheduler for timer tasks.': '点击 DISABLED 按钮以启用定时任务调度器。',
    "Maybe it's a broken project, check out the Projects page to delete it.": '项目可能已损坏，请到项目页面删除它。',
    "Maybe it's caused by failing to compare versions, you can check out the HELP section in the Deploy Project page for more info, and solve the problem in the Projects page.":
        '可能是版本比较失败导致的，可查看部署项目页面的帮助部分了解详情，并在项目页面中解决问题。',
    'Maybe the project had been deleted, check out the Projects page.': '项目可能已被删除，请查看项目页面。',
    'Make sure that your Scrapyd server is accessable.': '请确认你的 Scrapyd 服务器可以访问。',
    "'pip install logparser' and run command 'logparser'": "执行 'pip install logparser' 并运行命令 'logparser'",
    "Scheduler after 'disable': paused": '调度器已暂停',
    "Scheduler after 'enable': running": '调度器已恢复运行',
    'title': '标题',
    'show more timer settings': '显示更多定时器设置',

    # Stats page labels
    'latest_crawl': '最近爬取时间',
    'latest_scrape': '最近抓取时间',
    'latest_log': '最近日志',
    'first_log_time': '首次日志时间',
    'latest_log_time': '最近日志时间',
    'current_time': '当前时间',
    'latest_item': '最新条目',
    'crawled_pages': '爬取页数',
    'scraped_items': '抓取条数',
    'shutdown_reason': '停止原因',
    'finish_reason': '完成原因',
    'log_critical_count': '严重日志数',
    'log_error_count': '错误日志数',
    'log_warning_count': '警告日志数',
    'log_redirect_count': '重定向日志数',
    'log_retry_count': '重试日志数',
    'log_ignore_count': '忽略日志数',
    'critical_logs': '严重日志',
    'error_logs': '错误日志',
    'warning_logs': '警告日志',
    'redirect_logs': '重定向日志',
    'retry_logs': '重试日志',
    'ignore_logs': '忽略日志',
    'latest_matches': '最新匹配',
    'log_categories': '日志分类',
    'crawler_stats': '爬虫统计',
    'crawler_engine': '爬虫引擎',
    'crawler_stats_dict': '爬虫统计字典',
    'crawler_engine_dict': '爬虫引擎字典',
    'REQUEST': '请求',
    'click to disable the scheduler for timer tasks': '点击禁用定时任务调度器',
    'click to enable the scheduler for timer tasks': '点击启用定时任务调度器',
    'sorted DESC': '降序排列',
    'got status:': '返回状态：',
    'You can': '你可以',
    '- ScrapydWeb - mobileui': '- ScrapydWeb - 移动端',
    'copied!': '已复制！',
    'WARNING+': '警告及以上',
    'True': '是',
    'False': '否',
    'additional': '更多',
    'day_of_week': '星期',
    'start_date': '开始日期',
    'end_date': '结束日期',
    'jitter': '抖动时间',
    'misfire_grace_time': '错过容忍时间',
    'coalesce': '合并执行',
    'max_instances': '最大实例数',
    'create_time': '创建时间',
    'update_time': '更新时间',
    'settings_arguments': '设置与参数',
    'selected_nodes': '已选节点',
    '* server *': '* 服务器 *',
    '* servers *': '* 服务器列表 *',
    'DATABASE': '数据库',
}


# Text containing dynamic values (job counts, ids, paths...) -> regex substitution.
PATTERN_TRANSLATIONS = [
    (r'^Pending \((\d+)\)$', r'等待中 (\1)'),
    (r'^Running \((\d+)\)$', r'运行中 (\1)'),
    (r'^Finished \((\d+)\)$', r'已完成 (\1)'),
    (r'^Task #(\d+)$', r'任务 #\1'),
    (r'^Task #(\d+) \((.*)\)$', r'任务 #\1 (\2)'),
    (r'^Result #(\d+)$', r'结果 #\1'),
    (r'^Run Spider \((.*)\)$', r'运行爬虫 (\1)'),
    (r'^PROJECT \(([^)]*)\), SPIDER \(([^)]*)\)$', r'项目 (\1)，爬虫 (\2)'),
    (r'^PROJECT \(([^)]*)\)$', r'项目 (\1)'),
    (r'^SPIDER \(([^)]*)\)$', r'爬虫 (\1)'),
    (r'^version \(([^)]*)\)$', r'版本 (\1)'),
    (r'^version: (.*)$', r'版本：\1'),
    (r'^\((\d+) projects?\)$', r'（\1 个项目）'),
    (r'^\[node (\d+)\]$', r'[节点 \1]'),
    (r'^Directory listing for (.*)$', r'目录列表：\1'),
    (r'^Reports of (.*)$', r'报告：\1'),
    (r"^No projects found in '(.*)' of the ScrapydWeb host, check and update the SCRAPY_PROJECTS_DIR option in the config file\.$",
     r"在 ScrapydWeb 主机的 '\1' 中未找到项目，请检查并更新配置文件中的 SCRAPY_PROJECTS_DIR 选项。"),
    (r'^Task #(\d+) not found$', r'任务 #\1 不存在'),
    (r'^task_result #(\d+) of task #(\d+) not found$', r'任务 #\2 的结果 #\1 不存在'),
    (r'^Pending \((.*)\)$', r'等待中 (\1)'),
    (r'^Running \((.*)\)$', r'运行中 (\1)'),
    (r'^Finished \((.*)\)$', r'已完成 (\1)'),
    (r'^Task #(\d+) not found\.?$', r'任务 #\1 不存在'),
    (r'^task_result #(\d+) of task #(\d+) not found\.?$', r'任务 #\2 的结果 #\1 不存在'),
    (r'^Task #(\d+) deleted\.?$', r'任务 #\1 已删除。'),
    (r'^task_result #(\d+) deleted\.?$', r'结果 #\1 已删除。'),
    (r'^Ignore apscheduler_job #(\d+)\.?$', r'忽略调度任务 #\1。'),
    (r'^apscheduler_job #(\d+) removed since task #(\d+) not exist\.?$', r'调度任务 #\1 已移除，因为任务 #\2 不存在。'),
    (r'^apscheduler_job #(\d+) removed\.?$', r'调度任务 #\1 已移除。'),
    (r'^apscheduler_job #(\d+) not found, check if task #(\d+) is finished\.?$',
     r'未找到调度任务 #\1，请检查任务 #\1 是否已结束。'),
    (r'^apscheduler_job #(\d+) is paused, resume it first\.?$', r'调度任务 #\1 已暂停，请先恢复它。'),
    (r'^apscheduler_job #(\d+) not found\. Task #(\d+) found\.?$', r'未找到调度任务 #\1，但任务 #\2 存在。'),
    (r'^apscheduler_job #(\d+) found\. Task #(\d+) found\.?$', r'已找到调度任务 #\1 和任务 #\2。'),
    (r'^apscheduler_job #(\d+) not found\.?$', r'未找到调度任务 #\1。'),
    (r'^apscheduler_job #(\d+) found\.?$', r'已找到调度任务 #\1。'),
    (r'^Task #(\d+) found\.?$', r'已找到任务 #\1。'),
    (r'^apscheduler_job #(\d+) after \'(.*)\': (.*)$', r'调度任务 #\1 执行 \2 后：\3'),
    (r'^job #(\d+) not found in the database$', r'数据库中未找到任务 #\1'),
    (r'^(\d+) in total$', r'共 \1 条'),
    (r'^last (\d+) of (\d+)$', r'显示最后 \1 条，共 \2 条'),
    (r'^Only file type of (.*) is supported$', r'仅支持文件类型：\1'),
    (r'^Ignore non-unicode filename (.*) in (.*)$', r'忽略非 Unicode 文件名 \1（位于 \2）'),
    (r'^Ignore scrapy\.cfg in illegal pathname (.*)$', r'忽略非法路径中的 scrapy.cfg：\1'),
    (r'^Found illegal filenames in (.*)$', r'在 \1 中发现非法文件名'),
    (r'^Recover deleted job: (.*)$', r'恢复已删除的任务：\1'),
    (r'^Fail to persist jobs in database: (.*)$', r'任务持久化到数据库失败：\1'),
    (r'^Mismatching logparser_version (.*) in local stats$', r'本地统计中的 logparser_version 不匹配：\1'),
    (r'^Using local stats: LogParser v(.*), last updated at (.*), (.*)$',
     r'使用本地统计：LogParser v\1，最后更新时间 \2，\3'),
    (r'^LogParser v(.*), last updated at (.*), (.*)$', r'LogParser v\1，最后更新时间 \2，\3'),
    (r'^Request to (.*) got code (.*), wait until LogParser parses the log\.?$',
     r'请求 \1 返回状态码 \2，请等待 LogParser 解析日志。'),
    (r"^'pip install logparser' on host '(.*)' and run command 'logparser'\. Or wait until LogParser parses the log\.?$",
     r"在主机 \1 上执行 'pip install logparser' 并运行命令 'logparser'。或等待 LogParser 解析日志。"),
    (r"^'pip install --upgrade logparser' on host '(.*)' to update LogParser to v(.*)$",
     r"在主机 \1 上执行 'pip install --upgrade logparser' 以将 LogParser 升级到 v\2"),
    (r"^'pip install --upgrade logparser' to update LogParser to v(.*)$",
     r"执行 'pip install --upgrade logparser' 以将 LogParser 升级到 v\1"),
    (r"^'pip install logparser' on host '(.*)' and run command 'logparser' to show crawled_pages and scraped_items\.?$",
     r"在主机 \1 上执行 'pip install logparser' 并运行命令 'logparser' 以显示 crawled_pages 和 scraped_items。"),
    (r"^'pip install --upgrade logparser' on host '(.*)' and run command 'logparser' to update LogParser to v(.*)$",
     r"在主机 \1 上执行 'pip install --upgrade logparser' 并运行命令 'logparser' 以将 LogParser 升级到 v\2"),
    (r'^Using local logfile: (.*)$', r'使用本地日志文件：\1'),
    (r'^Fail to request logfile from (.*) with extensions (.*)$', r'从 \1 请求日志文件失败，扩展名为 \2'),
    (r'^Set up the LOCAL_SCRAPYD_LOGS_DIR option to speed up the loading of scrapy logfiles for the LOCAL_SCRAPYD_SERVER (.*)$',
     r'请配置 LOCAL_SCRAPYD_LOGS_DIR 选项以加快加载 LOCAL_SCRAPYD_SERVER \1 的 Scrapy 日志文件'),
    (r'^Ignore seen running job: (.*), started at (.*)$', r'忽略已见过的运行中任务：\1，开始于 \2'),
    (r'^Ignore seen pending job: (.*)$', r'忽略已见过的等待中任务：\1'),
    (r'^Ignore seen finished job: (.*), started at (.*)$', r'忽略已见过的已完成任务：\1，开始于 \2'),
    (r'^apscheduler_job #(\d+) (.*)$', r'调度任务 #\1：\2'),
    (r'^Kill PID (.*)$', r'终止进程 \1'),
    (r'^Python version: (.*)$', r'Python 版本：\1'),
    (r'^main_pid: (.*)$', r'主进程 PID：\1'),
    (r'^logparser_pid: (.*)$', r'LogParser 进程 PID：\1'),
    (r'^poll_pid: (.*)$', r'轮询进程 PID：\1'),
    (r'^scheduler\.state: (.*)$', r'调度器状态：\1'),
    (r'^scrapydweb_pid: (.*)$', r'ScrapydWeb 进程 PID：\1'),
]


# Strings inside <script> blocks (and template JS fragments) -> Simplified Chinese.
RAW_JS_TRANSLATIONS = {
    'Force unclean shutdown?': '强制关闭？',
    "It's recommended to use Google Chrome for a better experience.": '建议使用 Google Chrome 以获得更好的体验。',
    'Mobile device detected, switch to mobile UI?': '检测到移动设备，是否切换到移动端界面？',
    'No selected nodes found, check out the Servers page': '未找到已选节点，请查看服务器页面',
    'Select a log or txt file first': '请先选择 log 或 txt 文件',
    'Select a log or txt file': '请选择 log 或 txt 文件',
    'Would you like to STAR and help improve ScrapydWeb?': '是否给 ScrapydWeb 点个 Star 支持一下？',
    'window.localStorage is not available': 'window.localStorage 不可用',
    ', check out the log of ScrapydWeb': '，请查看 ScrapydWeb 日志',
    '. Check out the log of ScrapydWeb': '。请查看 ScrapydWeb 日志',
    'None of the nodes are selected in the Servers page': '服务器页面中未选择任何节点',
    'None of the nodes are selected, continue?': '未选择任何节点，是否继续？',
    'Select at least one node': '请至少选择一个节点',
    ' nodes selected': ' 个节点已选择',
    'Reaching the first node': '已到达第一个节点',
    'Reaching the final node': '已到达最后一个节点',
    'Reaching the first selected node': '已到达第一个已选节点',
    'Reaching the final selected node': '已到达最后一个已选节点',
    'Fail to read window.localStorage': '读取 window.localStorage 失败',
    'Add Task & Fire Right Now': '添加任务并立即执行',
    'Add Task & Pause It': '添加任务并暂停',
    'Add Task': '添加任务',
    'All Columns': '全部列',
    "Click the 'Check CMD' button first": '请先点击“检查命令”按钮',
    'Select a project first': '请先选择项目',
    'project is required': '项目名称不能为空',
    'spider is required': '爬虫名称不能为空',
    'version is required': '版本不能为空',
    'the task is being executed': '任务正在执行中',
    'Simply rotate your screen to get the table restyled. Force restyle anyway?':
        '旋转屏幕即可重排表格，仍要强制重排吗？',
    'No projects found. Check out the Projects page.': '未找到项目。请查看项目页面。',
    'Skip pending job: ': '跳过等待中的任务：',
    'Start to deploy project on remaining nodes?': '是否在剩余节点上开始部署项目？',
    'Start to execute command on multinodes?': '是否在多节点上执行命令？',
    'Start to run spider on remaining nodes?': '是否在剩余节点上运行爬虫？',
    'Status / List info': '状态 / 列表信息',
    'check out results of the task': '查看任务结果',
    'click to delete the task and its results': '点击删除任务及其结果',
    'click to hard reparse (SLOW)': '点击重新解析（较慢）',
    'click to pause the task': '点击暂停任务',
    'click to request the latest cached version (FAST)': '点击获取最新缓存版本（较快）',
    'click to resume the task': '点击恢复任务',
    'click to stop the task forever': '点击永久停止任务',
    'check out added tasks and exception log': '查看已添加任务及异常日志',
    'click to fire the task right now': '点击立即执行任务',
    'click to update or copy the task': '点击更新或复制任务',
    'alert switcher': '告警开关',
    'alert working time': '告警生效时间',
    'select a file to upload': '请选择要上传的文件',
    'See details below': '详见下方',
    'Parsed by ': '解析者：',
    'by LogParser: ': '来自 LogParser：',
    'a log or txt file': 'log 或 txt 文件',
    'skip unselected nodes in the Servers page': '在服务器页面跳过未选择的节点',
    'loading...': '加载中...',
    ', last updated at ': '，最后更新时间：',
    ' secs ago, press to reload (SLOW)': ' 秒前，点击重新加载（较慢）',
    ' secs ago, click to hard reload (SLOW)': ' 秒前，点击重新加载（较慢）',
    ' secs ago, ': ' 秒前，',
    ' secs ago': ' 秒前',
    'click to hard reload (SLOW)': '点击重新加载（较慢）',
    'press to reload (SLOW)': '点击重新加载（较慢）',
    ' got status: ': '，返回状态：',
    'Loaded <span': '已加载 <span',
    'Parsed <span': '已解析 <span',
    'REQUEST got status: ': '请求返回状态：',
    'REQUEST to ': '请求 ',
    ' got code: ': '，返回状态码：',
    'click to test': '点击测试',
    'more timer settings': '更多定时器设置',
    'Click DISABLED button first. ': '请先点击 DISABLED 按钮。',
    'Click DISABLED button first': '请先点击 DISABLED 按钮',
    'Run Spider': '运行爬虫',
    'lazy loading': '懒加载中...',
    "No projects found in '": "在 '",
    "' of the ScrapydWeb host, check and update the SCRAPY_PROJECTS_DIR option in the config file.":
        "' 中未找到项目（ScrapydWeb 主机），请检查并更新配置文件中的 SCRAPY_PROJECTS_DIR 选项。",
    ' is required': ' 不能为空',
    'the project name': '项目名称',
    'the job id': '任务 ID',
    'the project version': '项目版本',
    'Scrapyd server': 'Scrapyd 服务器',
}


TRANSLATIONS = {html_lib.unescape(k): v for k, v in RAW_TRANSLATIONS.items()}
TRANSLATIONS.update(RAW_JS_TRANSLATIONS)
for k in sorted(TRANSLATIONS, key=len, reverse=True):
    pass  # keep dict ready for exact lookups

_REGEX_TRANSLATIONS = [(re.compile(p), r) for p, r in PATTERN_TRANSLATIONS]

_SKIP_TAGS = SKIP_TAGS
_ATTR_RE = re.compile(
    r'''(?<![:\w-])((?:title|placeholder|alt|aria-label|label|no-data-text)\s*=\s*)(["'])(.*?)\2''',
    re.S,
)


def _normalize(text):
    return re.sub(r'\s+', ' ', text.replace('\xa0', ' ')).strip()


def translate_text(text):
    """Translate one text node, preserving surrounding whitespace."""
    match = re.match(r'^(\s*)(.*?)(\s*)$', text, re.S)
    lead, core, trail = match.groups()
    if not core.strip():
        return text
    normalized = _normalize(html_lib.unescape(core))
    zh = TRANSLATIONS.get(normalized)
    if zh is not None:
        return lead + zh + trail
    for pattern, repl in _REGEX_TRANSLATIONS:
        if pattern.match(normalized):
            return lead + pattern.sub(repl, normalized) + trail
    return text


def translate_js(js):
    """Translate quoted UI strings inside inline JavaScript."""
    for english in sorted(RAW_JS_TRANSLATIONS, key=len, reverse=True):
        chinese = RAW_JS_TRANSLATIONS[english]
        if english in js:
            js = js.replace(english, chinese)
    for pattern, repl in _REGEX_TRANSLATIONS:
        js = pattern.sub(repl, js)
    return js


class _HTMLTranslator(HTMLParser):

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.result = []
        self._skip_stack = []

    def _translate_starttag(self, raw):
        def repl(match):
            prefix, quote, value = match.groups()
            translated = translate_text(value)
            if translated != value:
                return '%s%s%s%s' % (prefix, quote, translated, quote)
            return match.group(0)
        return _ATTR_RE.sub(repl, raw)

    def handle_starttag(self, tag, attrs):
        raw = self.get_starttag_text()
        if not self._skip_stack:
            raw = self._translate_starttag(raw)
        self.result.append(raw)
        if tag in _SKIP_TAGS:
            self._skip_stack.append(tag)

    def handle_startendtag(self, tag, attrs):
        raw = self.get_starttag_text()
        if not self._skip_stack:
            raw = self._translate_starttag(raw)
        self.result.append(raw)

    def handle_endtag(self, tag):
        self.result.append('</%s>' % tag)
        if self._skip_stack and self._skip_stack[-1] == tag:
            self._skip_stack.pop()
        elif tag in self._skip_stack:
            self._skip_stack.remove(tag)

    def handle_data(self, data):
        if self._skip_stack:
            if self._skip_stack[-1] == 'script':
                self.result.append(translate_js(data))
            else:
                self.result.append(data)
            return
        translated = translate_text(data)
        if translated == data:
            self.result.append(data)
        else:
            self.result.append(html_lib.escape(translated, quote=False))

    def handle_comment(self, data):
        self.result.append('<!--%s-->' % data)

    def handle_decl(self, decl):
        self.result.append('<!%s>' % decl)

    def handle_pi(self, data):
        self.result.append('<?%s>' % data)

    def unknown_decl(self, data):
        self.result.append('<![%s]>' % data)


def translate_html(html):
    parser = _HTMLTranslator()
    parser.feed(html)
    parser.close()
    return ''.join(parser.result)


def get_ui_language():
    """Current UI language: language cookie first, then LANGUAGE config."""
    from flask import current_app, has_request_context, request
    if has_request_context():
        cookie = request.cookies.get(LANGUAGE_COOKIE)
        if cookie in SUPPORTED_LANGUAGES:
            return cookie
    language = current_app.config.get('LANGUAGE', 'en')
    return language if language in SUPPORTED_LANGUAGES else 'en'


_JSON_MESSAGE_KEYS = ('message', 'tip', 'msg', 'reason', 'error')


def _translate_json(data):
    if isinstance(data, dict):
        result = {}
        for key, value in data.items():
            if key in _JSON_MESSAGE_KEYS and isinstance(value, str):
                result[key] = translate_text(value)
            else:
                result[key] = _translate_json(value)
        return result
    if isinstance(data, list):
        return [_translate_json(item) for item in data]
    return data


def translate_response(response):
    """Flask after_request hook: localize HTML and JSON responses when UI language is zh."""
    if get_ui_language() != 'zh':
        return response
    if response.mimetype == 'text/html':
        response.set_data(translate_html(response.get_data(as_text=True)))
    elif response.mimetype == 'application/json':
        try:
            data = response.get_json()
        except Exception:
            return response
        if data is not None:
            translated = _translate_json(data)
            if translated != data:
                import json
                response.set_data(json.dumps(translated, ensure_ascii=False))
    return response
