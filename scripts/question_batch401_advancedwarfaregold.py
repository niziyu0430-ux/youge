"""Call of Duty: Advanced Warfare Gold Edition, native Steam Windows app 209650."""

from question_authoring import pack, source, three_situations


STORE = 'https://store.steampowered.com/app/209650/Call_of_Duty_Advanced_Warfare__Gold_Edition/'
GOLD = 'https://store.steampowered.com/oldnews/?appids=209650&enddate=1704096000&feed=steam_release'
ACH = 'https://steamcommunity.com/stats/209650/achievements/'
PLAY = 'https://www.youtube.com/watch?v=-tpYISDypA4'

SOURCES = [
    source('AW14_PC', 'Activision Steam · 2014 原生 Windows 主体', STORE, 'official_store',
           'Gold Edition 同 App 的原生 Windows 正式本体，米切尔及 Atlas 背景。'),
    source('AW14_STORY', '原生 PC 完整实录 · 米切尔、威尔、艾恩斯', PLAY,
           'firsthand_gameplay_reference', '核对米切尔故事开端、Atlas、伊洛娜、吉迪恩和正式主线叙事。'),
    source('AW14_CHAP', '原生 PC 完整实录 · Induction、Atlas、Sentinel', PLAY,
           'firsthand_gameplay_reference', '核对独有章节、画面变化、正常读档和任务选择。'),
    source('AW14_GROW', 'Steam 精确 App 正式成就 · 战役情报及游戏外骨骼升级', ACH,
           'official_achievement', '本体确有 Intel 收藏与抽象的游戏角色升级进度；不包括现实硬件。'),
    source('AW14_SURV', 'Activision Windows 支持 · Exo Survival 模式',
           'https://support.activision.com/content/atvi/support/web/en/call-of-duty--advanced-warfare/articles/call-of-duty-advanced-warfare-exo-survival-mode.html',
           'developer', '本体的独立生存模式和多层地图进度，题目仅用游戏轮数、队友和场景。'),
    source('AW14_GOLD', 'Steam 产品发布页 · Gold Edition 的 Havoc', GOLD, 'official_store',
           'Steam 黄金版含本体及首个 DLC Havoc，不混后续 DLC 和其他平台额外组合。'),
    source('AW14_HAVOC', 'Activision 公告 · Havoc 四张图与 Outbreak',
           'https://investor.activision.com/static-files/6d2498f5-0a83-45ad-b1e6-a39d2bd349be',
           'developer', '确认 Outbreak 的 Atlas 员工故事与 Sideshow、Drift 等四图。只问虚构人物和装饰。'),
    source('AW14_ATLAS', 'Activision 正式游戏页 · Atlas 与游戏声画',
           'https://www.activision.com/games/call-of-duty/call-of-duty-advanced-warfare',
           'developer', '明确角色和故事情境。题面只问游戏内人物视角、外观和界面。'),
]
for item in SOURCES:
    item['checked_at'] = '2026-12-01'


SCENES = [
    ('米切尔开头最想追哪一段', '正式本体开篇人物。', (
        ('《Induction》里米切尔和威尔刚同场。你听完两人的对话，还是先多看几眼城市开场？',
         '听完，两个人怎么认识想弄懂|看城，一开始的画面就挺少见', 's a', 'AW14_STORY AW14_CHAP'),
        ('从战役菜单回来，你接米切尔的下一幕，还是重看威尔刚出现在画面里的那段？',
         '接米切尔，想知道故事接下来往哪走|回去看威尔，有几句第一次没听清', 'q s', 'AW14_STORY AW14_CHAP'),
        ('序章刚看完，已经走到《Atlas》。你先继续新认识的艾恩斯的剧情，还是回去重看开头？',
         '接艾恩斯，想知道 Atlas 这条线怎样开始|重看开头，先把两位老人物认全', 'w c', 'AW14_STORY AW14_CHAP AW14_ATLAS'),
    )),
    ('Atlas人和地方先看哪个', '公司是游戏虚构设定，人物取舍可直接回答。', (
        ('第一次看到 Atlas 内部的演出。你听艾恩斯讲这地方，还是先多留意场景的模样？',
         '听艾恩斯，刚听见这个名字想弄懂|看里面的样子，和上一章完全不一样', 's a', 'AW14_ATLAS AW14_STORY'),
        ('吉迪恩和米切尔开始有自己的对白。你停一下听完，还是接着看这一章的下一场景？',
         '听完，想多知道这两个角色怎样相处|接下一幕，刚来到的新地方还没看清', 's w', 'AW14_STORY AW14_CHAP'),
        ('重看《Atlas》的话，你挑艾恩斯正式出场的部分，还是米切尔以后再回来看这家公司的那段？',
         '看正式登场，想重新认识那个时候的人|看后段，想把开头留下的疑问接起来', 'r p', 'AW14_ATLAS AW14_STORY AW14_CHAP'),
    )),
    ('到Sentinel后重新看谁', '真实人物与章节回访。', (
        ('故事走到《Sentinel》。你继续看米切尔和伊洛娜，还是先回《Atlas》重看一段旧话？',
         '继续，想看看现在这组人要做什么|回旧章，知道后续以后想再听艾恩斯', 'q s', 'AW14_STORY AW14_CHAP'),
        ('看到吉迪恩后段的选择。你留当前进度继续，还是翻回他第一次和米切尔同场？',
         '接进度，着急知道后面怎么走|回第一次，两个人后来变化挺大', 'q s', 'AW14_STORY AW14_CHAP'),
        ('一段故事里伊洛娜和米切尔都出场了。你想把人物关系先弄清，还是先看换到别处后的场景？',
         '先理关系，以前漏听了几句|先看新场景，地点变了想多看看', 'p w', 'AW14_STORY AW14_CHAP'),
    )),
    ('一份游戏情报或一项成长', '战役收集与虚构成长菜单。', (
        ('某一章的 Intel 还没收全。今晚你重开旧章补一个，还是接米切尔正在看的后续？',
         '先补一个，喜欢把这一章收齐|先接后续，眼下对剧情更感兴趣', 'c s', 'AW14_GROW AW14_STORY'),
        ('米切尔的战役升级页刚开出选择。你现在花一次游戏点数，还是留到再玩一章后？',
         '现在花，下一次想试一下变化|先留着，还没弄清平时喜欢什么', 'f y', 'AW14_GROW AW14_CHAP'),
        ('打开章节列表能看到漏掉的情报。你补这一章，还是回米切尔的升级页看看自己的进度？',
         '去补情报，清单中有一处一直没补|看升级，想看走到这一段角色长了多少', 'c g', 'AW14_GROW AW14_CHAP'),
    )),
    ('旧关重来用什么节奏', '正式游戏菜单和个人表现。', (
        ('《Induction》已经开在任务列表。你按原来的难度重温，还是选更难的一档重来？',
         '原难度，能好好看人物对白|换难度，想试一个没适应过的节奏', 's t', 'AW14_CHAP AW14_STORY'),
        ('这个战役已经玩过一阵。你读最近的记录，还是跳到最记得的《Atlas》？',
         '接最近记录，故事停哪儿还记得|回《Atlas》，想单独重看这一节', 'q h', 'AW14_CHAP'),
        ('还剩十几分钟，原战役到了新一章。你读新章的开场，还是复习上个旧章漏听的对白？',
         '看新章，想先接着人物看下去|补旧对白，有个地方原来没有听清', 'q c', 'AW14_CHAP AW14_STORY'),
    )),
    ('生存或单人选择', '有本体生存、同伴与常规战役替换。', (
        ('Exo Survival 熟图玩过几回。你再开同一图比轮数，还是试刚打开的另一档地图？',
         '同图，成绩方便和原来对照|新图，这一回想认识不同的场景', 'k w', 'AW14_SURV'),
        ('朋友来了想开 Exo Survival。你提议先开熟图让他认认界面，还是一起看新图？',
         '熟图，喜欢先让大家都玩得顺|新图，难得能和朋友一起第一次看', 'o w', 'AW14_SURV'),
        ('如果一直玩战役：你回米切尔的《Atlas》，还是先看伊洛娜后段的一次出场？',
         '回 Atlas，想在熟一段中找回手感|看伊洛娜，想顺着新段落走', 'h s', 'AW14_STORY AW14_CHAP'),
    )),
    ('黄金版附带玩法想开哪个', 'Havoc 及本体替换。', (
        ('已经玩过 Havoc 的 Outbreak。这次想看看 Atlas 员工自己的故事，还是回本体续米切尔？',
         '看 Outbreak，员工视角还没读全|回米切尔，惦记主线接下来的事', 'w s', 'AW14_GOLD AW14_HAVOC AW14_STORY'),
        ('Havoc 里的 Drift 和 Sideshow 都没看过。你先开喜欢的场景风格，还是约朋友一起挑？',
         '先按画风挑，想看看哪个最合眼|让朋友一起挑，今天想一起看个新地方', 'a o', 'AW14_GOLD AW14_HAVOC'),
        ('只玩本体，今晚你打算重开早期的一幕看布景，还是在任务清单续《Sentinel》前后？',
         '重看布景，上次一闪就过没留心|续 Sentinel，今天想跟完当前的人物线', 'a q', 'AW14_CHAP AW14_STORY'),
    )),
    ('睡前把游戏停在哪个菜单', '有充分适配初玩和常玩玩家的入口。', (
        ('战役的升级已经选好，这一晚还有一点时间。你先进入当前章节，还是用熟悉的生存图试短局？',
         '接当前章节，进度到哪儿还记得|开生存熟图，想结算一轮再下线', 'q h', 'AW14_GROW AW14_CHAP AW14_SURV'),
        ('《Atlas》的一段对话已经看完。你现在接到下一幕，还是改天从这一章开头重看？',
         '接下一幕，正想知道后面出场的人|改天重看，开头几句还没听够', 'q h', 'AW14_STORY AW14_CHAP'),
        ('回到任务清单，想补漏掉的 Intel，也有易懂的一段剧情想看。只能做一件，先做哪边？',
         '补 Intel，已经有一处记在心里|接剧情，想陪米切尔把这一段走完', 'c s', 'AW14_GROW AW14_STORY'),
    )),
    ('谁的开头留得最久', '回忆真实人物与前后关系。', (
        ('想到《高级战争》，你先想起米切尔和威尔的开头，还是艾恩斯现身之后的感觉？',
         '想到两个人的开头，那幕我还记得很清楚|想到艾恩斯，故事从他出场就转了一个样', 'r s', 'AW14_STORY AW14_ATLAS'),
        ('玩过《Atlas》，先记得公司的样子，还是米切尔第一回进到里边时的对白？',
         '记得样子，画面一亮就有新感觉|记得对白，重看才听得出意思', 'a s', 'AW14_STORY AW14_CHAP'),
        ('玩到后面，你更记得伊洛娜和吉迪恩，还是一次换到陌生场景的开场？',
         '记得两个人，后续让我回想起早期|记得陌生场景，换地图以后像接了另一段', 's w', 'AW14_STORY AW14_CHAP'),
    )),
    ('这档留了哪些记录', '回忆游戏问卷用途的收集、成长和章节。', (
        ('回忆战役那一档，最想把 Intel 再补上几件，还是把最后一次升级的过程重过一遍？',
         '补 Intel，几章总还缺一点|看升级，记得好不容易配成习惯的样子', 'c b', 'AW14_GROW'),
        ('重新看到关卡清单，你更喜欢一下挑出自己喜欢的关，还是那行行进度从零读过去？',
         '直接挑一关，短时间也能回最熟的|按进度读回，想把整段故事从头串起来', 'h q', 'AW14_CHAP AW14_STORY'),
        ('几段回去重看过的对白里，最容易记住那次的新发现，还是后来慢慢熟起来的角色？',
         '新发现，重开才知道漏了几个字|熟角色，他们从开头到后面变了不少', 'w s', 'AW14_STORY AW14_CHAP'),
    )),
    ('哪种短局有自己的味道', '游戏内的单人模式和附加内容各有回忆。', (
        ('Exo Survival 玩熟后，你更记得和朋友见面开局，还是在已熟悉的关刷到最高轮数？',
         '记得朋友，先挑图的时候最热闹|记得最高的那回，结束时终于越过旧记录', 'o k', 'AW14_SURV'),
        ('回忆 Havoc，你印象深的是 Outbreak 的员工画面，还是 Drift、Sideshow 那种不同地点？',
         '记得员工，和米切尔原来的视角不同|记得地点，一换图就是另一种风格', 's a', 'AW14_HAVOC AW14_GOLD'),
        ('只玩战役时，你记得的是米切尔的声音，还是第一次看到 Atlas 把角色放到一个新场景里？',
         '记得声音，故事开端几句一听就懂|记得画面，场景换掉才知道到了下一幕', 's a', 'AW14_STORY AW14_ATLAS'),
    )),
    ('下回玩会打开哪个', '具体有游戏本体和已随版发生的额外体验。', (
        ('再回来，你想从《Induction》重看米切尔起点，还是去本体生存开以前最熟的一关？',
         '重看开端，想接一段熟悉的故事|开生存，自己常玩的那一张想再看看', 's h', 'AW14_CHAP AW14_SURV'),
        ('想给别人看黄金版的记忆。你选伊洛娜后段的一幕，还是 Outbreak 区别主线的开场？',
         '选伊洛娜，原作人物最能说明我喜欢什么|选 Outbreak，同一家公司原来还有别的视角', 's w', 'AW14_STORY AW14_HAVOC AW14_GOLD'),
        ('还有一晚可以再玩。你去任务菜单补 Intel，还是回《Atlas》看这个地方刚出现的画面？',
         '补 Intel，愿意把漏过的几段做好|回 Atlas，开场的样子当时没看够', 'c a', 'AW14_GROW AW14_CHAP'),
    )),
]

PACKS = [
    pack('advancedwarfaregoldwindows', '使命召唤：高级战争 黄金版', ['steam-209650'],
         'Sledgehammer 原生 Steam Windows 黄金版，含完整本体以及官方确认的 Havoc；按游戏内场景与菜单出题。',
         [three_situations(number, title, purpose, *variants)
          for number, (title, purpose, variants) in enumerate(SCENES, 1)],
         notes=('题包本体随时可答，不要求后来售卖的扩展或联网。实际表现仅取虚构场景和游戏角色。',)),
]
PACKS[0]['sources'] = SOURCES
