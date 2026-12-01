"""Call of Duty: Ghosts, Infinity Ward's native Steam Windows work (app 209160)."""

from question_authoring import pack, source, three_situations


STORE = 'https://store.steampowered.com/app/209160/Call_of_Duty_Ghosts/'
PRESS = 'https://s.activision.com/press/games/callofdutyghosts/pressmaterials/Call_of_Duty_Ghosts_Fact_Sheet_FINAL.pdf'
MANUAL = 'https://www.callofduty.com/content/dam/atvi/callofduty/ghosts/manuals/Ghosts-Manual-PC-en.pdf'
ACH = 'https://steamcommunity.com/stats/209160/achievements/'
PLAY = 'https://www.youtube.com/watch?v=l5WeS2GDDdk'

SOURCES = [
    source('CG13_PC', 'Activision Steam · 独立 Windows 本体', STORE, 'official_store',
           'Infinity Ward 2013 原作的原生 PC 商品，单人、可见小队角色及独立合作模式。'),
    source('CG13_STORY', '原生 Windows 正式本体全流程 · 家人和 Riley', PLAY,
           'firsthand_gameplay_reference', '核对埃利亚斯、洛根、赫什、犬莱利和洛克的剧情。只写人物表现和场景。'),
    source('CG13_CHAP', 'PC 正式流程 · Ghost Stories、No Man’s Land 与后续', PLAY,
           'firsthand_gameplay_reference', '核对第一个父亲故事和各章标题、早期城市、后续场景剪辑。'),
    source('CG13_MENU', 'Activision 官方 Windows 手册 · 战役选择', MANUAL, 'official_manual',
           '独立故事菜单、重玩和原有战役进度。游戏里的难度选项只询问体验。'),
    source('CG13_INTS', 'Steam 该 App 正式成就 · Rorke Files', ACH,
           'official_achievement', '有单人关卡和洛克档案的收藏记录，不使用真实资料或线路。'),
    source('CG13_LOOK', 'Activision 原发布资料 · Create-A-Soldier', PRESS, 'developer',
           '有自建角色、外观选择，保留不同角色式样。只询问人物和视觉。'),
    source('CG13_SQD', 'Activision 原发布资料 · Squads 和 Safeguard', PRESS, 'developer',
           '原作小队模式、可用自己已建角色、单人和多人形式，Safeguard 是独立玩法。'),
    source('CG13_EXT', 'Activision 原作首发公告 · Extinction',
           'https://investor.activision.com/news-releases/news-release-details/new-era-call-dutyr-begins-today',
           'developer', '本篇已包含独立虚构 Extinction 合作、角色成长与自定义，不采用额外战役或生物细节。'),
]
for item in SOURCES:
    item['checked_at'] = '2026-12-01'


SCENES = [
    ('父亲的故事什么时候听', 'Ghost Stories 实际开场和人物。', (
        ('《Ghost Stories》里埃利亚斯开始给两兄弟讲故事。你先听完，还是多看看他们身边的环境？',
         '听完，想知道父亲为什么讲这段|看看环境，开头的画面我很在意', 's a', 'CG13_STORY CG13_CHAP'),
        ('序章已经看过一次。你重开听埃利亚斯讲话，还是继续洛根走过的下一段？',
         '回序章，还有两句父亲的话想听清|往后接，想看两兄弟接下来怎样', 'c q', 'CG13_STORY CG13_CHAP CG13_MENU'),
        ('一开始只够玩一章。你先把两兄弟的开场看全，还是在已开放列表里找最想去的地图？',
         '看两兄弟，人物关系想从头接|挑最想去的，今晚想回熟悉的场景', 's h', 'CG13_STORY CG13_MENU'),
    )),
    ('莱利和两兄弟的出场', 'No Man’s Land 记住场景与团队。', (
        ('到了《No Man’s Land》，莱利出现在小队身边。你多看看莱利的镜头，还是接赫什接下来的话？',
         '看看莱利，平常很少见这个角色视角|接赫什，兄弟俩的剧情还没听完', 'a s', 'CG13_STORY CG13_CHAP'),
        ('第一次玩到圣迭戈这段。你想看看两兄弟和莱利同场，还是多认认新出现的城市画面？',
         '看三人同场，想看看他们平时怎样互动|认城市，新地图有几处样子没想到', 'o w', 'CG13_STORY CG13_CHAP'),
        ('已经能重选早期章节。你回莱利刚出现时的段落，还是打开此前没有看全的后半章？',
         '回莱利，搭档出场那节很有印象|看后半章，旧档还有一段没有看完', 'h q', 'CG13_STORY CG13_CHAP CG13_MENU'),
    )),
    ('重玩一章还是走下去', '战役菜单按其真实入口出题。', (
        ('故事菜单里已通关的章节能选。你直接接最新存档，还是回《Ghost Stories》再看一次？',
         '续存档，想把现在这段接起来|回序章，想重新听出现的第一段话', 'q s', 'CG13_MENU CG13_CHAP'),
        ('又回到章选择页。你照原先的难度重看，还是换高一档试试熟章？',
         '照原难度，想专心看画面和人|换一档，自己想试一个不同节奏', 'a t', 'CG13_MENU'),
        ('这一晚只够十几分钟。你先续前次的洛根，还是打开常看的《No Man’s Land》？',
         '续洛根，想保持故事的次序|回熟章，一下就能玩到记得的场景', 'q h', 'CG13_MENU CG13_STORY CG13_CHAP'),
    )),
    ('洛克的档案还差几份', 'Rorke Files 是确认过的收藏。', (
        ('旧章节里还有一份洛克档案没收。你重开它补档案，还是往后看当前的故事？',
         '重开补一份，已经记了好几回|跟故事走，新进度马上有变化', 'c q', 'CG13_INTS CG13_MENU'),
        ('刚收了一份洛克档案。你先听或看清它，再接洛根的事，还是以后翻旧记录？',
         '先看看，想把人物前后的话连起来|留以后，当前故事不想打断', 's q', 'CG13_INTS CG13_STORY'),
        ('一幕刚好讲到洛克，也还有文件没补。你先弄懂这段剧情，还是按收藏记录回早期？',
         '先弄懂这一幕，印象还新鲜|回早期补资料，想把漏过的记录都找到', 's c', 'CG13_STORY CG13_INTS CG13_MENU'),
    )),
    ('小队模式怎么开', '真实子模式，保留原版单人替换。', (
        ('Squads 里用老队伍玩过几回。你试另一入口，还是邀朋友用这套在 Safeguard 开一局？',
         '换入口，想看小队还能怎样玩|和朋友开 Safeguard，最想一起玩一轮', 'w o', 'CG13_SQD'),
        ('小队角色已有常用样式。今晚再做个造型，还是约好友直接用老队开图？',
         '做新造型，好久没挑过别的|用老队，想趁大家都到了先开', 'a o', 'CG13_SQD CG13_LOOK'),
        ('只有单人战役经验时，你接两兄弟下一段，还是从旧章重看莱利的第一次出现？',
         '接下一段，先把故事看完|回莱利，想看这个搭档的镜头', 'q a', 'CG13_STORY CG13_CHAP CG13_MENU'),
    )),
    ('给角色留哪一套外观', '工整的角色外观或主线视觉替换。', (
        ('Create-A-Soldier 里原来那张脸已经熟。你保留它换配件，还是从另一张脸开始做？',
         '保留原脸，整体样子已经很喜欢|另做一位，想试换一种感觉', 'a i', 'CG13_LOOK'),
        ('给小队搭造型时，朋友能认出常用那套。你保留标志颜色，还是试个他们没见过的风格？',
         '留熟色，聚到一场大家都认得|换个样，今天想留下一张新造型', 'o a', 'CG13_LOOK CG13_SQD'),
        ('只玩故事时，回看加州开场，你先留意洛根和赫什的外观，还是先听父亲把话讲完？',
         '看外观，几个人一见就想认一下|听父亲，最想弄清开头讲的事', 'a s', 'CG13_STORY CG13_CHAP'),
    )),
    ('Extinction还是原章', '本体额外模式与单人可选。', (
        ('朋友能陪你开 Extinction。你先一起看看角色成长页，还是直接进熟悉的一段？',
         '一起翻页，原有配置想和朋友对照|先开一段，大家有空时比较难得', 'y o', 'CG13_EXT'),
        ('你已经玩过 Extinction。今晚想看没试过的角色样式，还是回它第一个记得的场景？',
         '看看样式，想换一种自己认得的角色|回熟地方，最想重新体验那张图', 'a h', 'CG13_EXT'),
        ('只玩战役时，下一次开游戏更想回埃利亚斯第一次讲故事，还是接洛根手里的存档？',
         '回埃利亚斯，喜欢把早期交代听全|接洛根，剧情刚讲到一半', 's q', 'CG13_STORY CG13_MENU'),
    )),
    ('最后一段停在哪儿', '明确的游戏入口和收藏。', (
        ('游戏还留着一个洛克档案没收。你花最后一会找旧档，还是把当前任务的开头看完？',
         '找旧档，想把这条收集接着做|听开头，给下一晚留一个记得住的剧情', 'c q', 'CG13_INTS CG13_MENU'),
        ('朋友开小队模式前，你有时间看一个内容。你试一套角色造型，还是先听完故事的对话？',
         '做造型，喜欢带自己搭的人物去玩|听完对话，主线那两个人还在说', 'a s', 'CG13_SQD CG13_LOOK CG13_STORY'),
        ('玩完《No Man’s Land》，你留到改天直接续，还是打开章节页挑另一个熟悉的场景再看？',
         '留到改天，今天停在一个合适的地方|再看熟景，有一段环境还没仔细看', 'h a', 'CG13_MENU CG13_CHAP'),
    )),
    ('这一版什么特别好认', '真实人物和视觉呈现。', (
        ('提起《幽灵》，你先记得洛根和赫什同场，还是莱利给你的第一眼印象？',
         '想起两兄弟，他们之间的对话很好记|想起莱利，不常见的搭档一出场就懂', 's a', 'CG13_STORY CG13_CHAP'),
        ('回想父亲讲故事的开头，画面与声音里你更容易留下哪一个？',
         '记得画面，打开头一章一下就认出|记得父亲的声音，像还在慢慢讲', 'a s', 'CG13_STORY CG13_CHAP'),
        ('想起早期的一张地图，你更记得那片城市的样子，还是画面切进下一段时的转折？',
         '记得城市，一眼能认得哪里是这一版|记得转折，当初没想到剧情会接到这里', 'a s', 'CG13_CHAP CG13_STORY'),
    )),
    ('重看故事是为啥', '实际收藏或人物回忆。', (
        ('找到洛克档案后，你最喜欢的是收集补齐，还是看明白了一段旧人物关系？',
         '喜欢补齐，有几处找了好久|喜欢懂了故事，才知道他在某段为什么那么说', 'c s', 'CG13_INTS CG13_STORY'),
        ('换一档难度重开时，你更记得从没体验的节奏，还是熟悉的故事仍然能看得顺？',
         '记得新节奏，同一幕也有不同感觉|记得熟故事，换点东西还想把它看完', 'i s', 'CG13_MENU'),
        ('旧章重新打开后，你更在意找到了上次漏的档案，还是终于把两位人物连续的对白听清？',
         '在意档案，之前记着没做完|在意对白，前后连上才听出意思', 'c s', 'CG13_INTS CG13_STORY CG13_MENU'),
    )),
    ('小队样子和游玩记忆', '小队、造型与单人回退。', (
        ('回想 Squads，你先记得自己慢慢配出的角色，还是和朋友围着它挑地图那会儿？',
         '记得角色，做完就想留下来|记得选图，队伍一起碰到新东西更有意思', 'a o', 'CG13_LOOK CG13_SQD'),
        ('回想 Extinction，你更记得队里的同伴，还是之前一直想尝试的新角色？',
         '记得同伴，那一局人都到齐了|记得换角色，后来才会用另一种玩法', 'o i', 'CG13_EXT'),
        ('只玩战役时，你记得最深的是一家人出现的顺序，还是莱利和队员同行的那些画面？',
         '记得人物，开头到后面听出来几层关系|记得画面，莱利一进场我就想起它', 's a', 'CG13_STORY CG13_CHAP'),
    )),
    ('隔段时间回来先干什么', '沿用当前作品的本体入口。', (
        ('过一阵回来，你想重走序章听父亲讲故事，还是翻一次小队角色的外观？',
         '先回序章，几个人的第一幕还记得|翻外观，有一套想配成不同风格', 's a', 'CG13_CHAP CG13_LOOK'),
        ('再开一次，你去补还没收到的洛克档案，还是看一段对赫什印象最深的剧情？',
         '补洛克档案，想把没完成的做齐|看赫什，最想回那个角色在场的地方', 'c s', 'CG13_INTS CG13_STORY'),
        ('只能玩一小会。你挑过去最熟的单人关，还是和朋友一起打开他们没碰过的小队入口？',
         '回熟关，十几分钟也能重看一幕|一起试入口，想听大家第一次怎么想', 'h o', 'CG13_MENU CG13_SQD'),
    )),
]

PACKS = [
    pack('callofdutyghostswindows', '使命召唤：幽灵', ['steam-209160'],
         'Infinity Ward 原生 Windows PC 作。覆盖本篇故事、可见小队模式、外观、游戏收藏与原作合作。',
         [three_situations(number, title, purpose, *variants)
          for number, (title, purpose, variants) in enumerate(SCENES, 1)],
         notes=('同官方本篇内容，非 HQ；不依赖后续 DLC，未玩合作或小队的可用基础战役替换。',)),
]
PACKS[0]['sources'] = SOURCES
