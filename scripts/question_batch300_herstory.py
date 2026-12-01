"""Her Story, Sam Barlow's 2015 Steam desktop edition (368370)."""

from question_authoring import SIGNALS, pack, source


def _source(key, title, url, kind, supports, limits):
    return {**source('HS300_' + key, title, url, kind, supports, limits), 'checked_at': '2026-12-01'}


SOURCES = [
    _source('PC', 'Steam：Her Story 2015 年 PC 原版',
            'https://store.steampowered.com/app/368370/Her_Story/?l=schinese', 'official_product',
            'Windows 和 macOS 正篇|英文原生界面、语音与字幕|虚构 1994 年七次录像',
            '仅 2015 年桌面版。'),
    _source('DEV', 'Sam Barlow 官网：虚构录像档案',
            'https://www.herstorygame.com/about/', 'official_product',
            '七次 1994 年访问|录像按说出的英文单词检索|VHS 美学与非线性角色叙事',
            '仅游戏内虚构档案。'),
    _source('VIDEO', 'Her Story 官方原版预告与界面录像',
            'https://www.youtube.com/watch?v=2TACPjFfofc', 'official_gameplay',
            '紫色查询窗口、录像定格|摄录画质和访谈人物',
            '录像事实交叉对照 PC 版呈现。'),
    _source('DESIGN', 'Sam Barlow 本人：IGF 提名访谈',
            'https://www.gamedeveloper.com/audio/road-to-the-igf-sam-barlow-s-i-her-story-i-',
            'developer_interview',
            '同一个词怎样连接不同录像|录像带质感|看过片段后会重新理解人物',
            '只用创作和镜头信息，不下判决。'),
    _source('CN', '中文社区首次发售报道：她的故事',
            'https://www.jiemian.com/article/721986.html', 'localization_reference',
            '通用中文名《她的故事》对应 Sam Barlow 的 Her Story',
            '中文标题仅用于辨识；题面保留 PC 英文按钮和原词。'),
    _source('UI', '原版 PC 实玩：完整界面、读我、查询与录像',
            'https://gamefaqs.gamespot.com/pc/162562-her-story/faqs/71925', 'firsthand_gameplay_reference',
            '初始检索词、五条上限、多词及引号|Query History、Add to Session、User Tags|字幕、反光、回放、DB Checker',
            '用普通游戏菜单和可检索词；不含清进度和特殊命令。'),
    _source('DAY1', '原版 PC 录像实录：6 月 18 日访谈与可检索词',
            'https://www.youtube.com/watch?v=iTBICTrd28U', 'firsthand_gameplay_reference',
            'Hannah 介绍名字拼法|Simon 的玻璃工作、Eric、酒吧、照片、家用电脑和日记',
            '用 18/06/94 的原始访谈，并对照 UI 来源中的 PC 逐段检索词。'),
    _source('CHAT', '桌面版实玩：开机、录像、聊天与读取',
            'https://adventuregamers.com/games/her-story', 'firsthand_gameplay_reference',
            '黄色小眼睛、影片时标|退出保存|电脑询问后可继续|服装、发型、杯子与吉他',
            '只用实玩中确认的剧情和步骤。'),
    _source('CLIPS', '实玩逐场录像：七段访谈与吉他',
            'https://www.appunwrapper.com/2015/06/30/her-story-walkthrough-all-video-clips-in-order/',
            'firsthand_gameplay_reference',
            '先后七次录像|Eve 和 Hannah|格拉斯哥、长发公主和吉他民谣',
            '只参考普通谈话；对人物身份保留故事中的不确定性。'),
    _source('TIMES', '1994 年七次采访实录顺序和吉他节点',
            'https://www.youtube.com/watch?v=Mq01p2t1iCU', 'firsthand_gameplay_reference',
            '6 月 18 日、6 月 25 日、6 月 27 日、6 月 30 日、7 月 1 日、7 月 2 日、7 月 3 日|吉他演唱',
            '不在题目中复述民谣歌词。'),
    _source('DOC', 'PC 游戏界面截图与实际查询',
            'https://pixeltwelve.com/guides/her-story-beginner-guide-search-clips-five-results',
            'firsthand_gameplay_reference',
            '有时间角标、红衣与空椅子的录像画面|用户标签|移动剪辑窗和查询窗口',
            '按截图可核项和 Steam 原生 UI 编写。'),
    _source('READ', 'DiGRA 论文：对 Her Story 的实际游玩观察',
            'https://dl.digra.org/index.php/dl/article/download/1017/1017/1014',
            'firsthand_gameplay_reference',
            '录像缺少发问声|玩家自己组织叙述和人物理解|多种故事解释',
            '用玩家观感取舍，保留故事歧义。'),
]


def _slot(number, topic, purpose, cases):
    variants = []
    for index, (scene, text, references, choices) in enumerate(cases):
        offset = (number + index - 1) % len(choices)
        variants.append({
            'key': ('V1', 'ALT1', 'ALT2')[index],
            'scene': scene,
            'text': text,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': ['HS300_' + key for key in references.split()],
            'modes': [],
            'options': [
                {'id': chr(65 + position), 'label': label, 'signal': SIGNALS.get(signal, signal)}
                for position, (label, signal) in enumerate(choices[offset:] + choices[:offset])
            ],
            'design_purpose': purpose,
            'interpretation_boundary': '根据自己看到的录像取舍；有需要可换到另一段已经看过的内容。',
        })
    return {'number': number, 'scene': topic, 'variants': variants}


PACKS = [pack(
    'herstorypc300', '她的故事（Her Story）', ['steam-368370'],
    'Sam Barlow 2015 年 Steam PC 原版。用 1994 年录像中的原名、原词和正式英文按钮标记场景。',
    [
        _slot(1, '下一次输入哪个新词', '比较留意人物、去处与意外细节的搜索方式。', [
            ('首次打开载有初始词的查询窗', '开机时检索框里已经有 MURDER。你会先看现成的几段，还是清空它，自己选一个词试试？', 'PC UI CHAT',
             (('先看已有结果，想先弄清档案在说谁', 'g'), ('自己试一个词，想看看搜出来的是什么', 'w'))),
            ('第一天 Simon 的工作录像同时提到镜子和工坊', '听到 Simon 会做镜子，也听到了玻璃工坊的名字。下一次你想搜 mirror，还是 Ernst？', 'DEV UI DAY1',
             (('搜 mirror，看看镜子还在哪里出现', 'w'), ('搜 Ernst，想多听一些 Simon 的工作和同事', 'r'))),
            ('第一天 Rockington Arms 短片提到酒吧女招待', '录像把那家酒吧叫作 The Rock，也提到了 Helen。你会先从酒吧名查起，还是搜 Helen？', 'DAY1 UI',
             (('搜 Rockington，想知道那家酒吧还出现过几次', 'p'), ('搜 Helen，想听其他片段怎么提到她', 'r'))),
        ]),
        _slot(2, '一排结果看不出头绪时', '比较收紧查询、从片段联想到别处和看完再动。', [
            ('姓氏 Smith 显示五条上限且人物全名已知', '搜 Smith 时，只显示最早五段。你会改搜全名 Simon Smith，还是先看这五段里漏掉的？', 'UI DAY1 DOC',
             (('加上名字，先把结果收窄到 Simon', 'p'), ('先看还没点过的小眼睛，想从里面捡个新词', 'w'))),
            ('播放六月十八日家庭电脑或日记片段并已收藏另一段', '一个收藏片段说到旧电脑，另一个说到日记。搜索栏空着，你更想先试 Amstrad 还是 diary？', 'DAY1 UI',
             (('搜 Amstrad，想看看这个不起眼的牌子还能连到哪', 'w'), ('搜 diary，想知道她为什么一直写日记', 's'))),
            ('先前引出同一家庭人物的查询已有完整搜索历史', '换了几个词，回来的还是熟面孔。你会点小钟看搜词历史，还是从收藏里重看一段？', 'UI CHAT DOC',
             (('点小钟，想找回当时没顺着查的那个词', 'navigation_information_review'), ('打开收藏，想从她的话里再听出一处细节', 'p'))),
        ]),
        _slot(3, '档案桌面开哪个窗口', '比较先知道工具怎么用、用记录定位或先自由浏览。', [
            ('初进仿旧电脑桌面且两份读我同时可用', '桌面有两份 Readme。你会读讲用法的那份，还是先看写给你的那份留言？', 'UI VIDEO',
             (('读用法，想先知道标签和回放怎么用', 'navigation_information_review'), ('看留言，先弄清我为什么坐在这台电脑前', 's'))),
            ('DB Checker 与缩略图同时可见的桌面', '刚看完一段，新结果还有黄眼睛。你会点下一张，还是先把 DB Checker 打开看进度？', 'UI DOC CHAT',
             (('点下一张，想保持刚才的线索', 'g'), ('看一眼进度格，想知道已经看到了哪一段', 'navigation_information_review'))),
            ('播放小窗盖住紫色档案的检索栏', '短片小窗盖住了紫色的查询框。你会把小窗挪开留着，还是关掉它专心查下个词？', 'DOC UI VIDEO',
             (('把窗口挪开，让旧画面和新结果都看得见', 'f'), ('关小窗，先把眼前的新搜索做了', 'g'))),
        ]),
        _slot(4, '要不要给这段留个记号', '比较直接收藏、做可检索标记和保持自然阅读。', [
            ('镜子录像预览附有 User Tags 和 Add to Session', '做镜子的那段以后可能还要看。你会存进会话，还是用 User Tags 加个自己记得住的标签？', 'DAY1 UI DOC',
             (('存进会话，下次直接从下方点回去', 'y'), ('打个标签，想以后能把它和同主题的录像一起搜出来', 'navigation_information_review'))),
            ('读到罗马旧照的结果还未点下一条', '她说带来的旧照是在罗马拍的。你想先收藏这段，还是用 Rome 试一次搜索？', 'DAY1 UI',
             (('收藏这条，想留下关于她和 Simon 的记忆', 'c'), ('先搜 Rome，看看其他录像会不会谈到这次出游', 'w'))),
            ('她拼读 Hannah 的短片仍停在下方会话栏', '你留了她拼读 Hannah 的那段。想看看名字里有什么，你会重听原片，还是搜 palindrome？', 'DAY1 DEV UI',
             (('重听她怎么念，一次听过去没留意发音', 'a'), ('搜 palindrome，看看其他录像怎么提这个词', 'p'))),
        ]),
        _slot(5, '准备怎么排手里的录像', '比较先按录制时间、沿搜到的人物一路鉴别，或由画面切入。', [
            ('先搜到七月片段后又捞到六月片段', '先看到 7 月一段，又找到 6 月一段。你会先对录像日期，还是顺着两段都提到的人接着查？', 'DEV UI DOC TIMES',
             (('先按日期把前后拼起来，想知道她什么时候改变了说法', 'p'), ('继续查这个人，想先多听几次她怎么说到他', 's'))),
            ('先看两段服装不一样的同一访谈室录像', '结果里一段穿红衣，一段穿别的衣服。你会先点开对日期，还是先听两段在说什么？', 'DOC CHAT TIMES',
             (('先看日期，看看两段相隔多远', 'navigation_information_review'), ('先听她说话，想知道两段有没有谈同一件事', 's'))),
            ('有空椅子缩略图及有黄色标记的讲述片段', '新结果里有张空椅子的缩略图，另一张能看到她本人。你会先点看起来空的，还是先看她在说什么？', 'DOC CHAT VIDEO',
             (('先点空椅子，想知道这个结果为什么会被搜到', 'w'), ('先听她说话，想顺着眼下的问题看下去', 'g'))),
        ]),
        _slot(6, '看和听的方式由你决定', '比较看清细节、保留视频氛围和换个节奏。', [
            ('回放一段没听清的英文录像', '有一段英国口音没听清，还能拖进度条重听。你会开英文字幕，还是先只凭声音再听一次？', 'PC UI CHAT',
             (('开英文字幕，想认准那个可能用得上的词', 'navigation_information_review'), ('先重听，想把她说话的感觉留住', 'a'))),
            ('剪辑和桌面反光都可正常显示', '旧电脑屏幕上的反光这次遮了点字。你会关掉反光效果继续查，还是保留这层老屏幕的感觉？', 'UI CHAT DESIGN',
             (('关掉反光，想把角落里的字看清', 'g'), ('留着，整个房间像真的映进来了', 'a'))),
            ('桌面回收站里能打开 Mirror Game', '回收站里翻到了 Mirror Game。你会先玩两步，还是放回去继续看录像？', 'UI CHAT',
             (('玩两步，想试试这个藏起来的翻棋游戏', 'i'), ('回录像，刚听到一个想接下去查的说法', 's'))),
        ]),
        _slot(7, '一段话能引出两条线', '比较跟人、物件或故事的不同线索。', [
            ('此前已听过格拉斯哥说法和两个说话人的名字', '格拉斯哥那段出来后，你会继续搜 Glasgow 对照出行说法，还是搜 Eve 看她怎么被提起？', 'UI CLIPS TIMES',
             (('查 Glasgow，看看不同录像对那段行程怎么说', 'p'), ('搜 Eve，想多听一点她和 Hannah 的故事', 'r'))),
            ('听到讲长发公主故事后可重听或重新查询', '她把回忆讲成了长发公主的故事。你会搜 Rapunzel，还是倒回去重听她怎样讲的？', 'UI CLIPS READ',
             (('搜 Rapunzel，想看这句童话会不会出现在别处', 'w'), ('重听，想读懂她为什么用这个故事说自己的事', 's'))),
            ('六月十八日听到 Eric 送手表与提到工作', '听到那块表是老板 Eric 送的。你会先查 Eric，还是跟着物件搜 watch？', 'DAY1 UI DEV',
             (('查 Eric，想先搞清他们几个怎么认识', 'r'), ('搜 watch，看看表会不会连到另一场访问', 'p'))),
        ]),
        _slot(8, '这次看到哪里收工', '比较自行收尾、保持搜索过程与追完收藏。', [
            ('桌面 SB 对话已经可以选继续或结束', '桌面聊天问你看完没有。现在你觉得大概懂了，你会确认看完进片尾，还是说没看完再留一会儿？', 'UI CHAT CLIPS',
             (('回答看完，想让自己拼出的故事在这里收住', 'g'), ('再留一会儿，想补上刚看到的那条线', 'c'))),
            ('旧桌面第二次进入会保留此前进展', '会话里还有一段准备重看的录像。你会现在点开，还是点 Log Off，下次从这里继续？', 'CHAT UI',
             (('现在看一遍，线索还记得清楚', 'g'), ('下次回来再看，想停一下再想', 'h'))),
            ('只找到一个简短的六月先期回答仍可拖回或关播放', '播到开头那段黑咖啡时，只听见一句很短的回答。你会直接切下条，还是拖回去再听一句？', 'DAY1 UI',
             (('切下条，更想知道下一段会谈什么', 'w'), ('拖回开头，想听清她说那句时的语气', 'a'))),
        ]),
        _slot(9, '她讲起自己的那一面', '比较回想关系、叙述方式与人物成长。', [
            ('Hannah 的姓名拼法已经和较后期 Eve 片段见过', '看完她们说名字的几段，你更放不下 Hannah 自我介绍的方式，还是 Eve 后来说自己的方式？', 'DAY1 CLIPS READ',
             (('Hannah 的介绍，让我记住她是怎么想自己的', 's'), ('Eve 后来说起自己时，好些事听起来一下变了', 'r'))),
            ('六月早段谈到从小记日记的录像片段', '她说从小就写日记。现在回想，你更想知道日记里当时记了什么，还是记得她为什么想写下来？', 'DAY1 DESIGN',
             (('想知道她当时记了什么，跟后来录像放在一起会怎样', 'p'), ('记得她说写东西能理顺一天，那句挺亲切', 'r'))),
            ('长发公主与身世叙述在七月尾段揭开', '把童话和七月最后一场的身世说法连起来时，你更记得童话本身，还是她为什么要那样讲？', 'CLIPS TIMES READ',
             (('记得那个童话，平常的故事放进来忽然不一样了', 'a'), ('记得她借童话讲自己的经历，那段话听懂后很难忘', 's'))),
        ]),
        _slot(10, '最记得哪种录像感', '比较演出、画面暗示和老桌面氛围。', [
            ('七月一日录像里吉他演奏的实录节点', '那段她拿起吉他的录像，你更记得唱出来的旋律，还是她难得用歌讲事的样子？', 'CLIPS TIMES DESIGN',
             (('旋律，光听前几声还能想到整段', 'a'), ('记得她换了讲法，和坐着回答的样子完全不同', 's'))),
            ('同一房间的杯子背景与人物相隔数日的镜头', '几次访问都在同一间屋里。你先想起桌上换过的纸杯和玻璃杯，还是她说话时的神情？', 'VIDEO CHAT CLIPS',
             (('桌上小物件，能让我分出那几场看着很像的录像', 'p'), ('她的神情，画面差不多时更能记住人', 'r'))),
            ('旧电脑录像带噪点与查看更明确的真实时标', '回想时最容易把你带回那台电脑的，是录像带的旧画质，还是角上明晃晃的 1994 年日期？', 'DEV DESIGN DOC',
             (('旧画质，一看就像翻到很久没人看的录像', 'a'), ('日期，可以把不同的片段和那七个日子连起来', 'navigation_information_review'))),
        ]),
        _slot(11, '找到可以串起一段的词', '比较偶然发现、查明前后与成就状态。', [
            ('录到外出和工作安排的六月一长段后常用词已搜过', '听到周五和周六那段后，你最记得把两天的事分清，还是从里面听到 The Rock 这个新去处？', 'DAY1 UI DEV',
             (('先想起那两天终于能排顺了，几个回答不再混在一起', 'p'), ('更记得酒吧的名字，突然明白下一步可以搜什么', 'w'))),
            ('七次访谈中已经读到彼此没有发问声的片段', '录像里只有她的回答。你更喜欢猜没录进去的问题，还是把相隔几天的两段话接起来听？', 'DEV READ CHAT',
             (('想猜被问了什么，她停顿的地方会给我想法', 'i'), ('喜欢对照前后两天，想知道她后来怎么改口', 'p'))),
            ('DB Checker 已大半变绿而仍有少数缺口', '进度格大多绿了，还有几处落单的红格。回头想想，你最爱填掉一个空格，还是找到让人物变清楚的那段？', 'PC UI CHAT',
             (('补掉一格更开心，快齐时会想把漏的都找回来', 'c'), ('更爱找到真想看的那段，一下懂了她为什么这么说', 's'))),
        ]),
        _slot(12, '离开桌面之后还会想什么', '比较对证据再思考、角色余韵和作者有意留下的空白。', [
            ('看过同一演员在不同场次呈现的两个名字后', '看过 Hannah 和 Eve 的说法后，你更愿意回想哪些细节能一起对上，还是留着两种理解慢慢想？', 'CLIPS READ DESIGN',
             (('想把能对上的录音和说法放回一块儿', 'p'), ('先留着两种理解，过几天再想也许还会变', 'w'))),
            ('虚构程序中播放结束字幕并已看过普通访谈', '片尾的影像和档案里的访问不太一样。你更想多看一会片尾，还是回想前面坐在桌前那个人？', 'CLIPS TIMES DESIGN',
             (('多看片尾，喜欢开头和结束画面能互相照应', 'a'), ('想起坐在桌前的人，她那几次变化还挂在心上', 'r'))),
            ('通过几种入口才能拼出同一失踪故事', '再玩一次，你最想从另一个词开始，看看会先撞见什么，还是按日期重看，补上第一次跳过去的地方？', 'DEV UI TIMES CN',
             (('换一个开头，想看看这次最先会相信谁', 'f'), ('按日期走，把七场访问从头理一遍', 'c'))),
        ]),
    ],
    notes=(
        '用已实证的 PC 原版检索、播放、标签、日期、会话与桌面设置。'
        '结局和人物身份均以玩家看到的片段为前提，不写成唯一答案。'
    ),
)]
