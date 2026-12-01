from question_authoring import SIGNALS, pack


PREFIX = 'LORTX'
NEWS = 'https://steamcommunity.com/app/2956680/allnews/'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('PC', 'Big Distraction Steam 简中《落逃之地 LORT》', 'https://store.steampowered.com/app/2956680/?l=schinese', 'official_store', 'Steam Windows 单人及合作、奇幻地图、强化、简中名称。', '仅已公开的 2956680 本体。'),
    reference('BUILD', 'Steam Windows 公开构建', 'https://steamdb.info/app/2956680/depots/', 'platform_metadata', '当前 public 26434658。', '只作版本识别。'),
    reference('NOV', 'Big Distraction 0.9.1 热修复', 'https://steamdb.info/patchnotes/26434658/', 'developer', 'Yeehaw Yonder Fields 小旋风、Trollhole Summit 兴趣点、Legend 锁、暗门箱与关卡。', '当前公开版已实装。'),
    reference('END', 'Big Distraction 正式 Endless Thirst 更新', 'https://store.steampowered.com/news/app/2956680/view/672881728134580622', 'developer', '尽头营地红门、无尽保留金币和属性、Stacy、Xavier、商贩和皮肤。', '不把开放的高难挑战当入门前提。'),
    reference('LOC', 'Big Distraction 简中公告', 'https://steamcommunity.com/app/2956680/allnews/?l=schinese', 'developer', '简中用语、界面、无尽相关更新及属性。', '没有可靠中译地名时加原名。'),
    reference('SHOPS', 'Big Distraction《Endless Thirst》商店详情', 'https://steamdb.info/patchnotes/26229789/', 'developer', '蘑菇三选一、符文汁商店、鸡重复交换、Fred 商塔、蛋与商人选择。', '已实装虚构资源。'),
    reference('UIT', 'Big Distraction 角色、属性、挑战及菜单音效', NEWS, 'developer', '声音、货币面板、挑战字样、湖外梯宫、营地假人、游戏设置与正式更新。', '不引用最新预告里的未发售内容。'),
    reference('AUG', 'Big Distraction《Shots and Prayers》更新', 'https://steamdb.info/patchnotes/24596796/', 'developer', '更早的任务类型、符文汁强化、合作和角色综览。', '当前公共版本保留的功能。'),
    reference('ART', 'Big Distraction 官方已发售画面实机', 'https://www.youtube.com/channel/UCaVyNZdrqpl5yvFsV8G6hJw', 'developer', '尽头营地、Stacy、秋日地形、主界面音乐并列。', '取已正式发布演示。'),
    reference('BASE', 'Windows 本体第一轮与角色主要属性实录', 'https://www.pcgamer.com/games/roguelike/lort-devs-reluctantly-tweak-the-fantasy-roguelikes-difficulty-after-players-complain-the-risk-of-rain-2-successor-is-too-hard-you-are-meant-to-die-and-learn-how-to-overcome-the-challenge/', 'firsthand_gameplay', '不同主要属性、单人公测体验、选项与学习节奏。', '只用现行保留内容，难度以官方说明为准。'),
]


SLOTS = [
    ('新一趟先选谁', '冒险者选择、解锁查看与已开难度分立。', [
        ('Stacy 的冰法师已能选。你会先用她开一局，还是继续用上次刚玩顺的角色？', 'END ART PC',
         [('选 Stacy，想从开局试另一种养法', 'i'), ('选老角色，这趟想把上回的进度走远一些', 't')]),
        ('刚在秋野营地找到 Xavier。返回选人时，你会先打开他的说明，还是先选上去试一圈？', 'END NOV UIT',
         [('读说明，想知道和手里几个角色差在哪', 'p'), ('选上就走，想在一趟里自己把他认熟', 'i')]),
        ('Legend 难度已经开了。你会换过去看看，还是先用刚解锁的冒险者打一趟平时的难度？', 'NOV END BASE',
         [('试 Legend，想知道新的关卡标准能走到哪', 'k'), ('留平时难度，想先把新冒险者用明白', 't')]),
    ]),
    ('符文汁这趟拿来做什么', '营地皮肤、路边商店与鸡蛋各是实际去处。', [
        ('碰到符文汁商人，能给这趟买强化，也能在营地换紫色皮肤。你把符文汁留给哪样？', 'END SHOPS AUG',
         [('先买强化，想让眼下这套效果早点成形', 'b'), ('存给皮肤，回到选人时也想看见这趟带回的东西', 'c')]),
        ('路上遇到可以用符文汁孵化的交易鸡蛋。你会当场打开，还是留着符文汁到下一个商人？', 'SHOPS END',
         [('打开，想看看它会换什么强化', 'i'), ('先留，后面遇到确实想要的东西再买', 'y')]),
        ('营地的商人有常用角色的紫色皮肤。你会先换到手，还是把符文汁留给以后常玩的另一个角色？', 'END SHOPS UIT',
         [('先换常用的，这几天选人最常点他', 'h'), ('先留给另一个，想攒出不同角色的样子', 'c')]),
    ]),
    ('开始叠新的强化吗', '蘑菇试买、Fred 商塔和交易鸡的选项互不相同。', [
        ('“三选一蘑菇”卖的三个强化里，有一个能接上现有组合。你是买它，还是攒金币等下一个点？', 'SHOPS END',
         [('买下，现在能确定它能接上这趟想做的事', 'b'), ('攒着，下一处看到的东西也许更想留', 'y')]),
        ('Fred 的塔有三种强化可换。你会接着叠已经会用的那项，还是换一个完全不同的效果？', 'SHOPS END UIT',
         [('接着叠，想知道一项强化累到后面会怎样', 'g'), ('换新的，这趟还没试过另一个方向', 'i')]),
        ('交易鸡反复给同一种强化，这个效果却不常用。你会拿几份试试，还是把手里的东西继续留着？', 'SHOPS END',
         [('换几份，想看看这个效果叠起来会不会有意思', 'i'), ('先留，已经确定要走的那条搭配更重要', 'b')]),
    ]),
    ('属性页先动哪一格', '局内升级、选择界面和选人说明建立取舍。', [
        ('属性提升选项出来了。你会继续点冒险者的主属性，还是给一直没用顺的那项补一点？', 'PC UIT BASE',
         [('继续主属性，想看看这一个方向能叠到哪', 'g'), ('补一项，想让当前搭配的短处少点', 'b')]),
        ('返回选人页，能看到被动图标和能力说明。你会先把常用角色的说明读完，还是拿着已熟悉的那套直接开局？', 'UIT END BASE',
         [('先看说明，想知道自己平时靠的是哪一个效果', 'p'), ('直接开局，更想用上一趟的手感继续打磨', 't')]),
        ('属性晶体刚出现可选项，你原来的强化也已经叠了好几层。你会顺着现有组合点，还是换项试试？', 'NOV UIT END',
         [('顺着点，想把已经有变化的那套接起来', 'b'), ('换一项，这个角色也许不只一种养法', 'i')]),
    ]),
    ('在地图多停一站吗', '可游玩的秋野商铺、Trollhole Summit 和数字任务奖励。', [
        ('走到 Yeehaw Yonder Fields，能去逛哥布林杂货铺。你会先逛店，还是沿熟路去找秋野营地？', 'END NOV SHOPS',
         [('先逛店，想看秋野的商铺和之前有啥不同', 'w'), ('先找营地，想尽快去看还有哪位冒险者', 'o')]),
        ('走过 Trollhole Summit 的下半段时，遇到以前没停过的兴趣点。会停下看看，还是按原计划往下走？', 'NOV END PC',
         [('停下来，原来这片地图还有没见过的地方', 'w'), ('按原计划走，想把现在选好的这一趟收一收', 'q')]),
        ('这趟碰到 Sportsball 任务，做完会给金币。你先在这儿把任务玩完，还是接着去下一个兴趣点？', 'END UIT',
         [('先做任务，想看看这回奖励能带到哪', 'q'), ('先探索，地图上还有没看过的那一处', 'w')]),
    ]),
    ('红门开了要怎么走', '无尽循环与现有进度而非未实装内容。', [
        ('到了尽头营地，红门能保留属性继续循环。你会往红门走，还是照这趟原来的目标收尾？', 'END NOV',
         [('走红门，想知道已经叠好的强化还能变成什么', 'i'), ('按原目标，想走完这次从开局就在做的事', 'q')]),
        ('已经用常用角色跑完一次循环。下回你想试新角色的首圈，还是继续用他把循环多推一轮？', 'END NOV UIT',
         [('试新角色，想看看首圈搭起来有什么不同', 'i'), ('留现有角色，想把自己的循环记录再推高', 'k')]),
        ('走进下一圈后，旧金币和强化都有保留。到新商贩时，你会接着堆原来的，还是开始往新方向换？', 'END SHOPS',
         [('接着堆，想看同一项还能成长到哪里', 'g'), ('往新方向换，能带着旧底子放心试一套新东西', 'b')]),
    ]),
    ('外观收藏往哪儿补', '用免费皮肤、解锁文本和已实现的成就。', [
        ('喜欢 Lionheart 皮肤，但这名冒险者还没跑过首圈。你会现在专门开一趟，还是先跑自己原来选的人？', 'END UIT',
         [('给他开一趟，想早一点把这件皮肤拿到', 'c'), ('沿用原来的人，想先把熟悉的那套玩顺', 't')]),
        ('皮肤页把新开的两件都标出了名字。你会先试紫色符文汁系列，还是选刚拿到的 Lionheart？', 'END SHOPS UIT',
         [('选紫色，想把角色改成更合意的一套', 'a'), ('选 Lionheart，想留住第一次进循环的纪念', 'c')]),
        ('打开挑战栏后，一个 Steam 成就快达成，另一侧又有没读完的解锁要求。你先补哪边？', 'END NOV UIT',
         [('先补成就，已经走到快结束的地方了', 'c'), ('先读解锁条件，想换个不同目标试试', 'w')]),
    ]),
    ('这一趟我们选怎么开', '真实单人、组队活动与菜单设置有三个独立选项。', [
        ('今晚朋友可能才上线，你会先单人跑一趟去找符文汁商人，还是等他们来再一起开？', 'PC AUG END',
         [('先自己跑，想照自己的节奏把商店看明白', 'y'), ('等他们一起，见到稀奇东西能当场聊', 'o')]),
        ('主菜单可以换音乐。你这趟想用秋野新曲开头，还是换回最早听惯的主题？', 'UIT END ART',
         [('用秋野曲，想让现在这版听起来不同一点', 'a'), ('换老主题，一听到它就像回到第一次打开游戏', 'h')]),
        ('刚解锁一种新任务，熟悉的任务类型也能挑。下一局你会开新的，还是照旧进熟悉的？', 'AUG NOV PC',
         [('开新的，想看看会把这趟带去什么地方', 'w'), ('照旧，想用同一个任务体验新换上的角色', 'f')]),
    ]),
    ('秋野和老地图会记得什么', '只回忆游戏地图、NPC 样子与画面。', [
        ('第一次到 Yeehaw Yonder Fields，最记得的是秋天那片颜色，还是发现哥布林居然开了间杂货铺？', 'END NOV ART',
         [('颜色，换到这一图就能认出来是秋野', 'a'), ('杂货铺，好奇这里会卖哪些别处没有的东西', 'w')]),
        ('Trollhole Summit 走过几次后，你最记得下半段找到的新地点，还是第一次认出原来熟路还能接回来？', 'NOV PC',
         [('新地点，没停过的那一段后来很想再走', 'w'), ('熟路能接回来，后来选路线心里有数很多', 'y')]),
        ('见过厕所精灵后，你还记得它说的怪话，还是它明明住在那个地方却做了特别细的表情？', 'UIT ART',
         [('怪话，后来每次遇到都想听听还会说什么', 's'), ('表情，没想到这种小角落也画得那么有意思', 'a')]),
    ]),
    ('这趟叠到哪一步最有感觉', '金币、叠加效果与角色差异分别回顾。', [
        ('第一次通过红门时，最有感觉的是金币和强化都跟过来了，还是自己真的走到了下一圈？', 'END NOV',
         [('东西跟上来，马上想看看已经叠好的东西还能怎样变', 'b'), ('走到下一圈，想把循环数字再往上推一推', 'k')]),
        ('在 Fred 塔上换过几次同种强化，你更记得组合越来越清楚，还是换出自己找了好久的那件？', 'SHOPS END',
         [('组合清楚，挑强化终于有一个想坚持的方向', 'b'), ('换出那一件，反复找它总算等到了', 'c')]),
        ('用 Stacy 和另一个冒险者分别开过一场后，你最先想到的是选人画面各有味道，还是属性要重想一遍？', 'END UIT BASE',
         [('画面和个性，选谁时连开局的感觉都会不一样', 'r'), ('属性，熟悉的取舍换个人就要另试一次', 'i')]),
    ]),
    ('回营地时最想留什么', '包括跑图回来、首圈奖励和能够自选的主题曲。', [
        ('拿到第一件 Lionheart 后，你更喜欢换上给自己看看，还是开始数还有哪些人没跑过首圈？', 'END UIT',
         [('先换上，想看看那件衣服适不适合这个人', 'a'), ('数还差谁，已经想把角色们的几件也补回来', 'c')]),
        ('紫色符文汁皮肤穿久了以后，是那套配色更有印象，还是还记得存够钱回到营地的那趟？', 'END SHOPS',
         [('配色，后来换人也想找看得顺眼的颜色', 'a'), ('那趟，第一次为一个自己真想要的东西攒够了', 'g')]),
        ('主菜单听过秋野曲和最早主题后，下次想再听哪首？', 'UIT END ART',
         [('秋野曲，会想到地图外面那些偏暖的颜色', 'a'), ('老主题，一响就想起最熟悉的冒险者', 'h')]),
    ]),
    ('哪一趟会想开回来', '保留单人、合作和成就可回顾体验。', [
        ('自己跑和跟朋友跑都玩过之后，你更想回去哪种？', 'PC AUG END',
         [('单人，比较容易照自己的顺序看店和强化', 'y'), ('合作，一路各自看到的东西能聊起来', 'o')]),
        ('看到新角色在选人页点亮时，你最期待按要求再解锁一位，还是用刚开的角色跑出新的手感？', 'END UIT NOV',
         [('再解锁一位，原来的空格一个个亮起来最有意思', 'c'), ('试新角色，好奇他能走一趟怎样的地图', 'i')]),
        ('做过几次 Sportsball 后，你更记得它突然变成小插曲，还是结算时终于把任务奖励拿到？', 'END UIT',
         [('小插曲，刚好让一趟路变得和前几局不同', 'w'), ('奖励，做完回头一看确实多了一项进展', 'q')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (prompt, source_keys, choices) in enumerate(rows):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': 'primary' if index == 0 else f'alt-{index}',
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{key}' for key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '以《落逃之地 LORT》Steam Windows 公开抢先体验的已玩内容选择。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.lort', '落逃之地 LORT', ['steam-2956680'],
    'Big Distraction Steam Windows 公开抢先体验 0.9.1（public 26434658）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('单人能回答主线版本情境，合作和无尽挑战内容可按经历换题。',
           '仅用已解锁角色、正式公开 Endless Thirst 的营地、交易、地图、样式与菜单。',
           '未采用新版本预告中的首图、炖锅、职业或其他未发布设定。'),
)]
