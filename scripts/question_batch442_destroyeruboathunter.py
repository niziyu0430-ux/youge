"""Daedalic / Iron Wolf 2023 原生 Windows 正式本体，围绕角色生涯、船桥视角、海况、战斗局后报告、教程界面和救援剧情。"""

from question_authoring import pack, source, three_situations


SOURCES = [
    source("DSTR_CN", "官方简中文 Windows 本体页面",
           "https://store.steampowered.com/app/1272010/Destroyer_The_UBoat_Hunter/?l=schinese",
           "official_store", "中文名、弗莱彻级舰桥、多站点、小中大自定义、大西洋天气时段、历史环境与语音"),
    source("DSTR_TW", "官方繁体版本地化",
           "https://store.steampowered.com/app/1272010/Destroyer_The_UBoat_Hunter/?l=tchinese",
           "official_store", "繁体名、同一 Windows 1.0 及四种规模选项"),
    source("DSTR_ONE", "Iron Wolf 1.0 正式发售公告",
           "https://steamcommunity.com/games/1272010/announcements/detail/3901868807315232709?l=english",
           "official_release", "2023-12-06，生涯模式、港口过场、任务变体、救援旁白和进度"),
    source("DSTR_COMEBACK", "Iron Wolf 免费 1.1.0 公告",
           "https://steamcommunity.com/games/1272010/announcements/detail/713416027239618169?l=english",
           "official_release", "菜单夜景、10 节教程、音效、较暗界面、存档和局末简报"),
    source("DSTR_DECK", "Iron Wolf 甲板与教程 2.1 公告",
           "https://steamcommunity.com/games/1272010/announcements/detail/714542561332561763?l=english",
           "official_release", "可走甲板、教程 2.1 和每局小结；续作及联机规划排除"),
    source("DSTR_ART", "开发组 1.0 发售报告",
           "https://ironwolfstudio.com/wp-content/uploads/2021/12/IWS_ESPI_5_2023_Destroyer-raport-po-premierze-pelnej-wersji.pdf",
           "official_release", "原版 1.0 Steam 发售与支持者包的区别"),
    source("DSTR_GUIDE", "Iron Wolf 站点与观察视角开发日志",
           "https://www.moddb.com/games/destroyer-the-u-boat-hunter/features/dev-diary-locations-and-gameplay",
           "official_guide", "舰桥、站点的窗外外观、海面观察和镜头"),
    source("DSTR_HIST", "Iron Wolf 官方历史版本记录",
           "https://steamcommunity.com/app/1272010/allnews/?l=english",
           "official_release", "生涯过场、救援任务、局末统计、角色声效与存读档修正"),
]
for evidence in SOURCES:
    evidence['checked_at'] = '2026-12-01'


SCENES = [
    ("open_mode", "生涯、教程或自定义的真实入口", (
        ("主菜单上有生涯和单场。只够玩一会儿时，你会点哪边？",
         "进生涯，接着看舰长这趟航程|开一场小规模，想很快看到海面|先回教程，只看自己一直不熟的界面", "s q t", "DSTR_CN DSTR_ONE"),
        ("生涯刚回到主菜单，下一次是续存档还是开一场自定义？",
         "回到同一段大西洋航程，想看它后面怎样|改成一场自定义，想看看不同的开场|先翻一下自己的进度页再选", "s i y", "DSTR_CN DSTR_ONE DSTR_HIST"),
        ("你想请朋友看五分钟，游戏里有港口开场和大西洋的单场。先打开哪个？",
         "给他看生涯的港口过场|直接开一场小规模，让他先看到海|让他进教程认舰桥，之后自己选", "r f o", "DSTR_CN DSTR_ONE DSTR_GUIDE"),
    )),
    ("bridge", "舰桥、瞭望机位与舰上画面", (
        ("刚登上弗莱彻级驱逐舰，你有一点空。先把视角放在哪？",
         "舰桥，想从舷窗看出去|瞭望视角，想把海平线看宽一点|先打开可切换的岗位列表，认认船里哪里能看", "r w y", "DSTR_CN DSTR_GUIDE"),
        ("舰窗外已经能看到船队，旁边有详细的岗位界面。你一般先干什么？",
         "站在舰桥看一会儿海和旁边的船|切一个自己还没熟的视角|翻站点列表，把自己常去的几个认全", "h w y", "DSTR_CN DSTR_GUIDE"),
        ("瞭望位刚换过来了，海面和舰桥里的颜色差很多。接下来想看哪里？",
         "在船外多看一点天色|切回舰桥，看看同一场景从窗内什么样|看一眼正在提示的游戏界面，再继续", "w a q", "DSTR_CN DSTR_GUIDE DSTR_HIST"),
    )),
    ("conditions", "昼夜、天气和单场观景比较", (
        ("自定义单场时你在挑海况。你更想看什么样的大西洋？",
         "挑光线亮一些的，想看清船和波浪|选一场夜里，想听海声、看灯光|按随机结果走，海上怎样都接受", "a r w", "DSTR_CN DSTR_COMEBACK"),
        ("上次的小规模单场给你留了深印象，再开一局想换什么？",
         "换一次规模，想把大一点的海面画面看全|换个时段，看光线会不会让同一片海变样|沿用上次的配置，给自己一个熟悉的开场", "w a h", "DSTR_CN DSTR_ONE"),
        ("游戏开始后天气不如你预想的明朗。你会怎样玩这局？",
         "按这次海况继续，看后面会是什么样|换角度，在舰桥窗边多看一会儿|把现在的海况记一下，下次开一局作对照", "w a p", "DSTR_CN DSTR_GUIDE"),
    )),
    ("lessons", "教程从怎么读到怎么回看", (
        ("你打开舰桥教程，屏幕上的文字和高亮同时出现。通常怎么跟？",
         "把这一行读完再照着做|先试高亮的控件，看屏幕下一步怎么教|先在界面里找控件的位置，顺手再按", "t f p", "DSTR_CN DSTR_COMEBACK"),
        ("新版教程能从十节里直接选。你只想补一个没弄懂的界面，会怎么开始？",
         "点自己刚才用到却没看懂的那节|从第一节再走一遍，把前面也认清|先看附带的视频，想知道整体怎样接起来", "q t p", "DSTR_COMEBACK DSTR_DECK"),
        ("你学过舰桥的第一段，现在回菜单还剩几分钟。接下来做什么？",
         "重新做一遍这段，试试看提示能不能少看|开一场小规模，看看真实界面跟教程是不是一样|先切去瞭望界面看看，再回这段", "t f w", "DSTR_GUIDE DSTR_CN DSTR_ONE"),
    )),
    ("ship_deck", "甲板走动与可替换的本体船景", (
        ("你用过更新后的甲板散步。刚走出来，你愿意先去看什么？",
         "想站到开阔一点的地方，多看几眼海|先看看从甲板回舰桥的角度|在原处听一下海声，再往船上别处走", "w a h", "DSTR_DECK DSTR_COMEBACK"),
        ("站在舰桥里面，窗外海浪拍到船旁。你会为这幕留点时间吗？",
         "留在窗边看一阵，不急着换|换到瞭望画面，看看同一片海的样子|补看一下左边面板，接着把这局推进", "h w q", "DSTR_CN DSTR_GUIDE"),
        ("船模里你最想先看清一个地方，才好记住自己在船上哪儿。你会选？",
         "先记舰桥的窗和仪表画面|先看外侧的瞭望位置和天色|先把游戏的站点菜单和实际景物对上", "r a y", "DSTR_CN DSTR_GUIDE"),
    )),
    ("career", "生涯、港口过场和救援剧情", (
        ("生涯开场，港口过场还在播。你更愿意怎么进入舰长这一段？",
         "把港口和旁白都看完，再接第一场|跟着对白读，想知道这趟船队是谁|尽快进入船桥视角，在之后的航程里慢慢认", "a s f", "DSTR_ONE DSTR_HIST"),
        ("生涯碰到救援的游戏变体，你在局末报告里想先看什么？",
         "先看这次救回了多少人|先看整段生涯进度接到哪里|先听完这段的结尾播报再读报告", "o g r", "DSTR_HIST DSTR_ONE DSTR_COMEBACK"),
        ("第一段短航程过去了，后面还有剧情和新的船队。你下一次打开想先做什么？",
         "续生涯，看看后面的港口和海况|自己开一场小规模，整理下刚学的界面|给这次航程留个进度，再试一次不同的开场", "s t i", "DSTR_ONE DSTR_CN DSTR_HIST"),
    )),
    ("audio", "原版语音、海声、字幕与新版界面", (
        ("舰桥里有人在报话，海声也很明显。你打算怎么听这一局？",
         "留着海声和语音，想像真坐在船里一样|留意字幕里的话，怕漏掉和生涯相关的一句|切到窗外视角，先听一会儿海面的声音", "r s a", "DSTR_CN DSTR_GUIDE DSTR_HIST"),
        ("屏幕亮，仪表或时钟却看一会儿才读清。玩下一场前你会怎么调？",
         "先试更好读的显示设置|先换到自己熟悉的船桥画面|找一小段教程，用静一点的场景看清文字", "y h t", "DSTR_CN DSTR_HIST DSTR_COMEBACK"),
        ("新版的主菜单会播放夜间船队，游戏也能直接进入存档。你会怎样用第一次打开的几分钟？",
         "让菜单多播一会儿，先听海声|进存档，想接上最熟悉的舰桥画面|看看声效和文字设置，让这一局更舒服", "a q y", "DSTR_COMEBACK DSTR_CN"),
    )),
    ("debrief", "局末小结、生涯存档与重开", (
        ("这一局告一段落，结尾有播报也有统计。你第一眼看哪里？",
         "看局末小结，想知道这一趟最后怎样算的|停一下把结尾语音听完|直接看生涯这一格走到哪里了", "p r q", "DSTR_COMEBACK DSTR_DECK DSTR_HIST"),
        ("存档前摆着过去的航程记录，你打算怎么留今天的进度？",
         "留存档，之后顺着这一段继续|暂停生涯，另起一场独立单场|先看看这次的简报，等自己记住再关", "g i p", "DSTR_ONE DSTR_HIST DSTR_CN"),
        ("你打完一小场准备退出，结算和主菜单都能回。最后停在哪？",
         "把结算读完整，记住这一局的成果|回主菜单，准备下回换一场|再看一次现场和结尾，记住这段海况", "k w a", "DSTR_ONE DSTR_HIST DSTR_COMEBACK"),
    )),
    ("memory_water", "船桥与大西洋照片的体验", (
        ("提起这款《驱逐舰》，你最容易想起哪一种海上画面？",
         "从弗莱彻级舰桥的窗向外看|瞭望画面里海面和远天接在一起|回到港口过场，看到船和人物", "r a s", "DSTR_CN DSTR_GUIDE DSTR_ONE"),
        ("想起某一局天气变化，你记得最深的是什么？",
         "海面光线比前一场完全不同|船桥里的声音让我觉得海离我很近|同一条船换个视角看很不一样", "a r w", "DSTR_CN DSTR_GUIDE"),
        ("再认一张这款游戏的截图，你会先认出哪样？",
         "弗莱彻船桥和玻璃窗|压在屏幕边上的岗位选单|大西洋海图色调和海面上的船队", "r y a", "DSTR_CN DSTR_GUIDE DSTR_COMEBACK"),
    )),
    ("memory_training", "教程、易读性和自学回顾", (
        ("回想第一次在《驱逐舰》里能自己认出岗位，你是靠什么熟悉的？",
         "按教学提示慢慢做过几次|在正局里不断切视角，自己认出来|把一两个常看的面板固定成习惯", "t f y", "DSTR_CN DSTR_GUIDE DSTR_COMEBACK"),
        ("哪件事最容易让你觉得自己已经跟上这作的节奏？",
         "能从舰窗景色切回要读的页面|能在播报里听出这段快结束了|认得哪些教程会讲自己疑惑的部分", "f r q", "DSTR_GUIDE DSTR_HIST DSTR_COMEBACK"),
        ("你玩过新版的教程，哪点让你更容易把它当成一局游戏？",
         "选单把课程拆开，我愿意一次学一点|海声和提示音让我记住进度|文字留在屏上，我能跟着自己读完", "q r t", "DSTR_COMEBACK DSTR_DECK"),
    )),
    ("memory_career", "航程延续以及救援和报告", (
        ("回想生涯模式，哪种体验比开一次单场更让你牵挂？",
         "知道舰长的航程有下一段|留意同一批船沿途的结果|从短场到后面更长的场次，能感觉自己进步", "s o g", "DSTR_ONE DSTR_HIST"),
        ("某次救援场结束时，你更记得哪种收获？",
         "看到报告里救回来的人|知道船队的剧情还会继续|末尾的语音让我记住这段海上的事", "o s r", "DSTR_ONE DSTR_HIST"),
        ("你的局末报告最常留下什么印象？",
         "这局的结果比我预期好或差多少|哪个故事片段刚好接到下一场|哪条提示让我终于看懂结算在说什么", "k s p", "DSTR_HIST DSTR_COMEBACK DSTR_DECK"),
    )),
    ("memory_return", "回到原版的几个具体理由", (
        ("过一阵你还想回这款《驱逐舰》，更可能为了什么？",
         "从上次生涯的港口和航程接下去|自选规模开一场，看一种不同的天色|回舰桥教程把上回没读清的窗口弄明白", "s w t", "DSTR_ONE DSTR_CN DSTR_COMEBACK"),
        ("如果只留一段游玩回忆，你会挑哪段？",
         "透过舰桥的窗看海和船|某次航程结束，局末广播接上报告|在港口看见舰长登船那一刻", "a p r", "DSTR_CN DSTR_ONE DSTR_HIST"),
        ("朋友问这作最让你愿意再来一场的是什么，你想拿哪幕作例子？",
         "单场每回海况不同，想再看看|生涯一段接着一段，我想看舰长走完|船上能换位置，看同一个地方的两种样子", "w s i", "DSTR_CN DSTR_ONE DSTR_GUIDE"),
    )),
]


PACKS = [pack(
    "destroyeruboathunter2023", "驱逐舰：U型艇猎手", ["steam-1272010"],
    "2023-12-06 Steam Windows 1.0 正篇；甲板散步与教程新版用 2026 年公开版本，旧版玩家可换同槽基础情境。",
    [three_situations(n, key, purpose, *rows)
     for n, (key, purpose, rows) in enumerate(SCENES, 1)],
    notes=("以铁狼官方作品页面和实际界面为证据，只测本体的海上观景、角色、UI、教学及剧情。",),
)]
PACKS[0]['sources'] = SOURCES
