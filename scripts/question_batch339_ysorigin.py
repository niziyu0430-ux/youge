"""Original Ys Origin Windows Steam questionnaire."""

from question_authoring import SIGNALS


STEAM = 'https://store.steampowered.com/app/207350/Ys_Origin/?l=schinese'
XSEED = 'https://www.worldofys.com/origin/'
PC = 'https://gamefaqs.gamespot.com/pc/935850-ys-origin/faqs/64636'
ACHIEVEMENTS = 'https://steamcommunity.com/achievements/207350'


def source(key, title, url, fact, limit, kind='developer'):
    return dict(id=f'YSORIGIN_{key}', title=title, url=url, supports=[fact], limits=limit,
                kind=kind, checked_at='2026-12-01')


SOURCES = [
    source('STEAM', 'Steam · Ys Origin Windows 独立本体', STEAM,
           'Falcom 开发、XSEED Games 发行的独立 Steam PC 版于 2012-05-31 发售，单人。简体中文评测超过 50；本店未列内置中文。',
           '不采用其他正版平台的语言、解锁条件或控制布局。', 'official_store'),
    source('CNAME', '亚洲发行商 · 官方繁中名《伊蘇：始源》',
           'https://asia.gamesource-ent.com/zh-Hant-HK/news/detail/379',
           '同一作品的亚洲 Switch 发行商用《伊蘇：始源》；大陆 PC 社区常用《伊苏：起源》，可由 Steam 简中页评测核实。',
           '这里只作为别名证据，中文版主机功能与 Steam PC 版范围分开。', 'publisher_press'),
    source('HERO', 'XSEED PC 官方 · 尤妮卡、尤格和第三线', XSEED,
           '尤妮卡（Yunica Tovah）为见习骑士、近身武器及空中动作；尤格（Hugo Fact）使用法杖与 Eyes of Fact。Steam 通任意初始路线一次可解锁第三条。',
           'XSEED 的初始路线解锁口径对应 PC 正式版；已解锁内容才作为备选。', 'official_product'),
    source('THIRD', 'Falcom · 钩爪男子视角',
           'https://www.falcom.co.jp/yso/system/system06.html',
           '第三章路线由敌方钩爪男子叙事，遇到尤妮卡、尤格等搜索队的人；有快速移动、专属强化形态和动作。',
           '以路线视角与游戏内动画作答，不写进入结局的真实硬条件。', 'official_product'),
    source('JUMP', 'Falcom · 普通跳、二段跳与风技能',
           'https://www.falcom.co.jp/yso/system/system03.html',
           '拿到相应物品后可二段跳，让原来跳不到的高处可及。尤妮卡等的风技能可以拓宽部分横向跳跃。',
           '只问本体平台动作。尤格对应风技能为空中护盾，不把尤妮卡旋风的触感套给所有人。', 'official_product'),
    source('SKILL', 'Falcom · 尤妮卡与尤格技能',
           'https://www.falcom.co.jp/yso/system/system04.html',
           '两位角色拥有相异的风、雷、火技能。尤妮卡能用旋风和火焰，尤格有 Force Shield，法克特之眼显示为飘浮装置。',
           '不把西版角色技能名称当作 Steam 自带中文，也不写实际工具运用。', 'official_product'),
    source('BOOST', 'XSEED PC 官方 · Boost 和 Burst', XSEED,
           '三条路线都有 Boost 槽。槽满可临时强化；按存档进度可使用将槽快速耗尽的 Burst。',
           '不声称每位角色 Burst 的演出和效果一样，比较的是可见的游戏槽和时机。', 'official_product'),
    source('STATUE', 'Windows PC 实录资料 · 女神像、水晶与祝福', PC,
           '首层对话和三路线正文确认女神像、存档、水晶传送与 SP 祝福；可保存不同位置供回访。',
           '只用游戏内已经净化的像和当前可买的祝福。第三路线的界面有自身叙事称法。', 'firsthand'),
    source('ITEM', 'Windows PC 实录资料 · 面具与水龙鳞', PC,
           'Wailing Blue 的 Mask of Eyes 临时显示隐路但不显示敌人；水牢可得 Water Dragon’s Scales，在水下有明显差别。',
           '不提供隐藏位置答案，通过游玩面板或已掌握的路线比较。', 'firsthand'),
    source('ROO', 'PC 实录 · Roda Fruit 与塔里的 Roo',
           'https://www.youtube.com/watch?v=zcYXf7pa40M',
           'Windows 游戏实录逐层展示果实与可交流的小兽 Roo，多个地点需要回访或从岔道转过去。',
           '按玩家当前角色和到过地点回答，不保证所有路线给予相同道具。', 'firsthand'),
    source('FLOORS', 'Windows PC 实录资料 · 各层、支路和首领', PC,
           '楼层章节可核 Wailing Blue、水牢 Flooded Prison、Guilty Fire 火区、Silent Sands 及 Rado’s Annex；水牢头目为 Nygtilger。',
           '使用清楚的中文场景说明，不将首次游玩路线编造为开放世界。', 'firsthand'),
    source('BOSS', 'Falcom · 塔内巨大头目的玩法',
           'https://www.falcom.co.jp/yso/system/system05.html',
           'Falcom 展示能登上身体的双头敌人，以及在柱壁爬行的 Nygtilger；可通过正常试打观察不同动作。',
           '只处理巨大虚构怪物的可见游戏动作，不写外用危害或固定通关打法。', 'official_product'),
    source('EXTRA', 'Steam 与 XSEED · Time Attack、Boss Rush、Arena', XSEED,
           'PC 官方确认五档难度、可解锁计时、首领连战和竞技场，后者可解锁奖励和额外可玩角色。',
           '只问本地游戏玩法，不要求线上排名，不把额外角色写进主线剧情。', 'official_product'),
    source('EXTRAPC', 'Steam 成就 · 祝福、竞技场和 No-Fall', ACHIEVEMENTS,
           '启用 No-Fall、购买祝福、运行竞技场和支出 Bonus Shop 的 SP 都有 PC 成就。',
           '按已体验内容回想，不假定在挑战场景里可使用 No-Fall。', 'official_store'),
    source('STORY', 'XSEED PC 官方 · 双子女神与搜寻队', XSEED,
           '剧情设定在初代伊苏约七百年前；双子女神失踪，尤妮卡、尤格等到塔内寻找她们，第三线从另一侧补全故事。',
           '只取本作剧情；不借用初代塔的地点、亚特鲁的主线身份或续作结局。', 'official_product'),
]


GROUPS = [
    ('开档时玩哪一条路', '选择真正不同的起手角色和叙事进度。', [
        ('尤妮卡与尤格开局', '刚到角色选择。你想用尤妮卡贴近打，还是用尤格拉开距离？',
         [('尤妮卡，想先试挥斧和跳起来的手感', 't'), ('尤格，想先看两颗法克特之眼怎么跟着走', 'i')], 'HERO SKILL'),
        ('第三线视角或另一位搜寻队', '第一条线刚通，钩爪男子开出来了。你直接开第三线，还是先看另一位搜寻队成员怎么上塔？',
         [('开第三线，想看看原先在对面的人自己在做什么', 'i'), ('开另一位，想先把搜索队视角里的空当填好', 'f')], 'HERO THIRD STORY'),
        ('爬塔中途续档还是试一段新角色', '尤格的档已经到水牢。今天只有一小会，你想接着爬，还是开尤妮卡试试她的前几层？',
         [('接尤格，想趁还记得水牢怎么走先把这块玩完', 'f'), ('开尤妮卡，想换个角色重走一遍入口', 'i')], 'HERO FLOORS'),
    ]),
    ('认路和用动作补路', '二段跳、机关和游戏辅助形成三种不同抉择。', [
        ('新二段跳或继续找新的像', '二段跳到手了。你回去试原本够不着的高台，还是先找前面的女神像？',
         [('回旧高台，有个地方前面没能上去，一直想看看', 'i'), ('先找女神像，想把当前这段路推进到下一处存档', 'f')], 'JUMP STATUE'),
        ('高台旁的远处和眼下可达位置', '用尤妮卡看到一块隔得很远的平台。你想试试带旋风的跳法，还是先把容易到的这一侧走完？',
         [('试远台，想看旋风带过去的时候能到哪里', 'creative_edit_trial'), ('把这一侧走完，想先弄清脚下这一层连到哪', 'navigation_information_review')], 'JUMP SKILL'),
        ('故事跳台失误与开关', '主线里有段跳台反复掉下去。再试时，你想打开 No-Fall，还是保留原先设置？',
         [('打开，想先认清这段平台应该怎么接起来', 'navigation_information_review'), ('照原设置，想知道哪一下才是我自己一直没接上', 't')], 'JUMP EXTRAPC'),
    ]),
    ('在女神像边上怎么安排', '把传送、存档和已有 SP 的使用放进具体时点。', [
        ('祝福现在买还是留着', '女神像前的 SP 够买一种祝福。你现在就换，还是先把点数带到下一层？',
         [('现在换，想先用上一个眼下就有的选项', 'b'), ('先留着，想看看之后还有什么我更想用', 'y')], 'STATUE EXTRAPC'),
        ('先存当前楼层或者回小兽那儿', '刚碰到一座能存档的像，也想起上一段还留着一个 Roo。你先沿新层走一段，还是传回去？',
         [('继续走，想看看刚找到的这座像通向什么', 'i'), ('回 Roo 那儿，想把前面已经找到的一件事收尾', 'f')], 'STATUE ROO FLOORS'),
        ('去入口听队友或向塔上推进', '第一次拿水晶后，你认得了入口的女神像。想再听一会队友，还是先上 Wailing Blue？',
         [('回队友那儿，想听完搜寻队刚刚提到的情况', 'a'), ('先上塔，想早点亲眼看看第一段是什么样', 'i')], 'STATUE STORY FLOORS'),
    ]),
    ('看到收集线索的时候', '用 PC 版本确认的面具、水下道具和小兽做独立的探索决策。', [
        ('戴面具查看或回头找线索', '在 Wailing Blue 碰到可疑的墙。你戴面具看看，还是先绕一圈？',
         [('现在戴，想看看这面墙会不会多出一条路', 'i'), ('先走一圈，想知道正常看见的房间是什么样', 'navigation_information_review')], 'ITEM FLOORS'),
        ('水龙鳞回潜旧房或上楼', '水牢拿到水龙鳞之后，你会先回刚才没看完的水下房间，还是接着找往上的路？',
         [('回水下，想补上前面看得见却没走进去的地方', 'f'), ('往上找，想用新道具接着看看还有什么', 'i')], 'ITEM FLOORS'),
        ('Roda Fruit 当场还是往上带', '手上有 Roda Fruit，附近就有 Roo。你先去找它，还是继续爬塔？',
         [('过去打招呼，想看它碰到果子会做什么', 'r'), ('先接着走，想把这层路走完整再来', 'f')], 'ROO FLOORS'),
    ]),
    ('换一项能力看什么', '根据同一作品的虚构技能和 Boost 槽，分别观察控制偏好。', [
        ('尤格的护盾与法克特之眼', '尤格进了一个还不熟的房间。你想先试护盾，还是先用法克特之眼看清这一带怎么走？',
         [('试护盾，想先给自己一点认场地的时间', 'b'), ('先照平时来，想看普通状态下视线怎么跟得上', 'navigation_information_review')], 'HERO SKILL'),
        ('刚拿到火技能要不要试', '尤妮卡已经拿到红莲大剑。下一回进熟房间，你会立即试火焰，还是继续练旋风？',
         [('试火焰，想看同一片场地换种效果会怎样', 'creative_edit_trial'), ('练旋风，想把手上已经熟一半的动作接顺', 't')], 'SKILL HERO'),
        ('Boost 延长体验或用 Burst 看演出', 'Boost 已经开了，Burst 也能用了。现在你想把强化多留一会，还是立刻放掉看一遍？',
         [('留一会，想把强化前后的走位手感对照出来', 't'), ('现在用，想亲眼看看整屏演出什么样', 'a')], 'BOOST'),
    ]),
    ('卡在塔主时怎么继续', '具体头目和存档之间有合理的退回、观察或继续选项。', [
        ('水牢头目先读动作或回像补准备', '水牢的柱子上又爬出 Nygtilger。前一回没过，你直接再进看它下一轮，还是回像边检查祝福？',
         [('直接进，想把它绕柱子那一轮看完整', 'navigation_information_review'), ('回像边，先看已有的祝福里有没有我想换的', 'y')], 'BOSS STATUE FLOORS'),
        ('双头巨大首领先看演出或接动作', '巨大双头怪有一段会露出上半身。重来时你是先观察一次，还是直接照记得的路去试？',
         [('先观察，想确认上面的窗口什么时候出现', 'navigation_information_review'), ('照记得的路试，想把上次没接住的地方走顺', 't')], 'BOSS'),
        ('Epona 开场的重试目标', 'Epona 的早期交手已经见过。再试一遍，你更愿意专盯她动作，还是脱开这一段先去练熟自己的角色？',
         [('盯她，想知道哪个动作之后最有空隙', 'navigation_information_review'), ('先熟悉自己，想把本来还会按错的动作练顺', 't')], 'EXTRAPC HERO'),
    ]),
    ('知道结果后下一个故事去哪', '让地形、角色问话和主线切换形成明确选择。', [
        ('沙区和早层海蓝的往返', '走到沙区的女神像了。你接着走，还是传回 Wailing Blue 补漏？',
         [('接着走，想看看沙地和以前的楼层又会差多少', 'i'), ('回 Wailing Blue，想收完之前记着的一块', 'f')], 'FLOORS STATUE'),
        ('火区继续前进或回到搜寻队', '刚出火区，你会接着追女神的消息，还是传回去找搜寻队？',
         [('接着追，想顺着刚发生的事知道下一段', 'f'), ('回队伍那里，想看看其他人各自知道多少', 'r')], 'STORY FLOORS STATUE'),
        ('第三线遇到旧角色或回看上一线', '玩到钩爪男子遇见搜索队一边的人。你想把这一幕继续看下去，还是回旧档对照另一边？',
         [('继续看，想看看他此刻会怎么看这些人', 'a'), ('回旧档，想对照两边当时说过什么', 'game_recording')], 'THIRD HERO STORY'),
    ]),
    ('通关后开哪项', '按已解锁的 PC 正常模式取舍局长、成绩或奖励。', [
        ('一场首领计时或连战', '计时和首领连战都开了。今天你想把一位首领打顺，还是马上打一串不同的？',
         [('单场计时，想看自己能不能把熟悉的那一场收好', 't'), ('首领连战，想试着在不同节奏里保持状态', 'i')], 'EXTRA'),
        ('竞技场或难度再开', '竞技场已经解锁。下一局你想试竞技场的新一波，还是把自己喜欢的路线重开成另一个难度？',
         [('进竞技场，想看看不用爬塔时角色怎么用', 'creative_edit_trial'), ('重开路线，想知道熟悉楼层在另一档会怎样', 'i')], 'EXTRA HERO EXTRAPC'),
        ('奖励商店和下一场', '竞技场刚打完一轮。你先去 Bonus Shop 看能换什么，还是马上开下一场？',
         [('先去商店，想看看刚攒下的点够开哪个新选项', 'management_status_review'), ('马上再开，趁还记得上一轮哪里卡住了', 't')], 'EXTRA EXTRAPC'),
    ]),
    ('角色上塔的样子记住哪一幕', '基于三条路线的可辨认画面回顾体验。', [
        ('尤妮卡跳与尤格灵眼', '尤妮卡的旋风跳和尤格的法克特之眼，你用过以后先想起哪一个？',
         [('旋风跳，记得当时第一次够到了原来够不到的地方', 't'), ('法克特之眼，记得那两颗装置跟着角色动的样子', 'a')], 'HERO SKILL JUMP'),
        ('钩爪男子移动或强化演出', '玩完第三线，你更记得钩爪男子跑过熟悉楼层的速度，还是刚看见他进入强化的那一幕？',
         [('跑塔速度，走同一条路都像换了节奏', 'i'), ('强化演出，能马上想起身形变了之后的样子', 'a')], 'THIRD BOOST'),
        ('风与火的画面和手感', '尤妮卡两种技能都试过。你更容易想起旋风接跳台的那一下，还是火焰第一次铺开的样子？',
         [('旋风接跳台，记得手上怎么刚好接住它', 't'), ('火焰铺开，喜欢画面一下变得不一样', 'a')], 'SKILL JUMP'),
    ]),
    ('哪一层更想带别人看', '以塔内地形和生物留下的印象为主。', [
        ('水牢回头看与静沙第一次进', '水牢和 Silent Sands 都爬过。再开一个档，你最想带人看哪一层？',
         [('水牢，喜欢刚发现可以下水走的那一下', 'i'), ('Silent Sands，颜色和前面完全不一样，记得最清楚', 'a')], 'FLOORS ITEM'),
        ('看见隐路或在岔道见到 Roo', '有两件小事都碰过，戴面具看见隐路，还有在岔道遇到 Roo。哪件更会让你跟人提起这座塔？',
         [('隐路，突然理解之前墙边的异常时最有印象', 'navigation_information_review'), ('遇见 Roo，走了一段全是怪的地方突然有个小家伙', 'a')], 'ITEM ROO'),
        ('沿柱子的大虫或能站上去的首领', '回想塔里的大首领，你先想到沿柱子爬的那只，还是自己能跳到它身上的那只？',
         [('沿柱子爬的那只，记得追着它转时整个场地都动起来', 'a'), ('能跳上去的那只，记得第一次踩对位置的感觉', 't')], 'BOSS FLOORS'),
    ]),
    ('三条故事里哪种最值得重看', '回想搜寻、不同叙述位置和塔本身。', [
        ('第一次去找女神或第三线补上真相', '回想剧情，你更在意搜寻队初次进塔，还是钩爪男子那条线把前两条串起来的时候？',
         [('初次进塔，记得当时每个人还只知道一点', 'a'), ('第三线，最喜欢原来各自分开的事接起来', 'game_recording')], 'STORY THIRD'),
        ('第一次完成尤妮卡或尤格的故事', '两条初始线都通了。现在更想重开尤妮卡的视角，还是再看一次尤格的选择？',
         [('尤妮卡，记得她怎么一路跟搜寻队走到上层', 'r'), ('尤格，想重看他在几段关键对话里的反应', 'a')], 'HERO STORY'),
        ('同一座塔不同人走与同一角色不同难度', '多路通关以后，哪件事更让你想重开？',
         [('换路线看旧地点，喜欢认得房间却能看到不同对话', 'i'), ('同一人换难度，想看旧路线变难以后手上会怎样', 't')], 'HERO THIRD EXTRA'),
    ]),
    ('结束以后给自己留一件什么', '用真实通关后菜单和已打结果回顾长期动机。', [
        ('竞技场多走一波或旧首领先少几秒', '竞技场多撑过一波和给旧首领计时少掉几秒，哪项成绩更愿意记下？',
         [('竞技场，记得那几波是怎么一段接一段过的', 'game_recording'), ('单场计时，能认出自己练熟的是哪一个环节', 't')], 'EXTRA EXTRAPC'),
        ('噩梦首领和不坠落的跳台', 'Nightmare 里过得最险的首领，和 No-Fall 下练顺的跳台，你先想起哪个？',
         [('Nightmare 的首领，记得过去以后松一口气的感觉', 'f'), ('No-Fall 的平台，喜欢终于能把这一段看成一条路', 'a')], 'EXTRA EXTRAPC JUMP'),
        ('竞技场奖励和搜寻队的旧档', '通关以后再打开游戏，什么还会让你多留一会？',
         [('竞技场的新奖励，想看看解锁以后会多一种什么玩法', 'i'), ('搜寻队的旧档，想再看一次自己一路经过的场景', 'a')], 'EXTRA STORY STATUE'),
    ]),
]


def make_slot(number, group):
    scene, purpose, rows = group
    slot_id = f'YSORIGINPC{number:02d}'
    variants = []
    for index, (suffix, row) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows)):
        label, prompt, options, references = row
        if (number + index) % 2 == 0:
            options = options[::-1]
        variants.append(dict(id=f'{slot_id}.{suffix}', scene=label, text=prompt,
                             question_type='situational_action' if number <= 8 else 'experience_reflection',
                             source_ids=[f'YSORIGIN_{ref}' for ref in references.split()], modes=[],
                             options=[dict(id=chr(65 + i), label=option, signal=SIGNALS.get(signal, signal))
                                      for i, (option, signal) in enumerate(options)], design_purpose=purpose,
                             interpretation_boundary='按本人在 XSEED Windows Steam 版玩过的角色、层数与模式回答。'))
    return dict(id=slot_id, number=number, scene=scene, variants=variants)


PACKS = [dict(id='ysoriginpc', title='伊苏：起源（Ys Origin）', game_ids=['steam-207350'],
              scope='XSEED 的 Windows Steam 原生本体，三条路线、塔内探索、女神像及本地解锁挑战。',
              author_review='edition_verified_official_mechanics_checked_and_copy_reviewed',
              player_trial='not_performed', status='released_exploratory',
              editorial_notes=['Steam 英文为 Ys Origin；中文玩家常用“伊苏：起源”，亚洲主机发行版另作“伊蘇：始源”。Steam 本体未列简体中文。',
                               '遵循 XSEED 的路线、女神像和挑战范围；亚特鲁只可能在额外玩法中出现，不借用系列主线。',
                               '12 道专属加 4 道跨游戏题，最多补问 2 道，每道专属题可换两次。'],
              modes=[dict(id='default', label='伊苏：起源 · Steam PC 本体', initial_variants={})],
              slots=[make_slot(i, group) for i, group in enumerate(GROUPS, 1)])]
