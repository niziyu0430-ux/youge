from question_authoring import SIGNALS, pack


PREFIX = 'EO1581770'
NEWS = 'https://steamcommunity.com/app/1581770/allnews/'


def reference(key, title, url, kind, supports, limits):
    return {'id': f'{PREFIX}_{key}', 'title': title, 'url': url, 'kind': kind,
            'checked_at': '2026-12-01', 'supports': supports, 'limits': limits}


SOURCES = [
    reference('STEAM', 'THQ Nordic Windows Steam 本体', 'https://store.steampowered.com/app/1581770/SpellForce_Conquest_of_Eo/?l=schinese', 'developer', 'Steam App、2023 正式本体与简中界面、字幕。', '不引用同系列其他正传玩法。'),
    reference('BUILD', 'Windows public 19427202', 'https://steamdb.info/app/1581770/depots/', 'store_build_history', '2025-08-07 发布的 Windows 正式构建。', '排除开发测试构建。'),
    reference('CN', '发行版官方简中名称和成就对照', 'https://store.epicgames.com/achievements/spellforce-conquest-of-eo?lang=zh-CN', 'developer', '《咒语力量：征服埃欧大陆》、全火节点、法师议会、小屋、符文和英雄故事用语。', '中文名在 Epic 有官方记录，仍按 Steam 原生本体写。'),
    reference('OFFICIAL', 'THQ Nordic 正式本体说明', 'https://spellforceconquest.thqnordic.com/', 'developer', '三本体职业、魔导书、全火、会浮空的塔楼、城市与学徒。', '区分 Demon Scourge、Weaver’s Realms、Children of Nor。'),
    reference('NEWS', 'Owned by Gravity 本体免费英雄公告', NEWS, 'developer', 'Goberalt 独立小故事与公开构建时间。', '只问免费支线入口，排除同页付费故事。'),
    reference('SETUP', '开发者正式 1.6 与随机法师公告', 'https://store.steampowered.com/news/posts/?enddate=1727701593&feed=steam_community_announcements', 'developer', '随机法师、制作流派和法术学派、全火变动、工坊扩建。', '忽略未安装扩展才有的内容和现版本数值。'),
    reference('FILTER', '开发者正式自定义与精华过滤公告', 'https://store.steampowered.com/news/posts/?enddate=1677247378&feed=steam_community_announcements', 'developer', '难度细分、对手选项、塔楼库存精华过滤及饰品。', '不做制剂或危险化学建议。'),
    reference('FLOW', '初代 Steam 实玩｜全火分配面板', 'https://www.gamersheroes.com/game-guides/how-to-increase-tower-domain-size-in-spellforce-conquest-of-eo/', 'firsthand_gameplay', '魔力、研究、熟练度三个分配项，熟练度和塔楼领域。', '只用正式游戏里的魔法资源。'),
    reference('PLAY', '初代 PC 实玩｜塔楼、炼金与成长', 'https://note.com/chikahitujiya/n/na7e59fa5e9ee?hl=en', 'firsthand_gameplay', '本体初版塔楼扩建、学徒、专精、研究与三类制作。', '只采用实际在正式版本保留的菜单，不引用操作攻略。'),
    reference('ROOM', '实玩机制｜塔楼房间及扩建', 'https://spellforce.wiki.gg/wiki/Tower_%28CoE%29', 'firsthand_gameplay', '晶体室、水晶花园、法力和全火产出、房间蓝图与扩展栏。', '过滤付费房间。'),
    reference('TOWER', 'PC 实玩｜飞塔、学徒小屋、晶体室', 'https://steamcommunity.com/app/1581770/discussions/0/3830916907607925553/', 'firsthand_gameplay', '小屋纳入旅店，晶体室与扩建，飞塔保留领域的升级。', '题面不从经验推导战斗做法。'),
    reference('PAGES', '本体魔导书的界面与书页记录', 'https://spellforce.fandom.com/wiki/Grimoire', 'firsthand_gameplay', '创建时法术主次系、随研究解锁、七堡归还或保留书、学徒空页。', '只使用本体的学徒页、学校及探索。'),
    reference('CITY', 'PC 玩家实测｜金色原野、七堡与莱兰', 'https://steamcommunity.com/app/1581770/discussions/0/590687230526410091/', 'firsthand_gameplay', '议会道路、起点、两城任务、莱兰人族兵营蓝图。', '译名以英文出处识别，只问城镇关系和蓝图。'),
    reference('ARCHIVE', 'PC 实玩｜七堡失落图书与档案管理员', 'https://steamcommunity.com/app/1581770/discussions/0/684115754759620933/', 'firsthand_gameplay', '丢书、找回后由玩家自己选择交回或暂留。', '排除被报告的触发异常。'),
    reference('ART', '原版工匠实机', 'https://www.youtube.com/watch?v=P2yhUdAO1Sg', 'firsthand_gameplay', '学徒、本体工匠制作栏与资源。', '限符文和塔楼界面。'),
    reference('ACH', 'THQ Nordic Steam 本体成就', 'https://steamcommunity.com/stats/1581770/achievements/', 'developer', '飞塔、三职业、英雄故事、全火、法师议会一页。', '不使用后续 DLC 专属成就。'),
]


SLOTS = [
    ('这次开档做哪种法师', '从本体建角列表、随机项和起点做不同决定。', [
        ('开新档时，你选能炼药的炼金术士，还是选能做符文的工匠？', 'STEAM BUILD CN OFFICIAL ART',
         [('选炼金术士，想用材料试出几种药水', 'w'), ('选工匠，想把自己做的符文搭成一套', 'b')]),
        ('创建角色时，能自己定学派，也能随机出一名法师。你更愿意怎么开？', 'SETUP OFFICIAL PAGES',
         [('自己选，法术和制作我已经想好怎么搭', 'r'), ('随机出一位，拿到不熟的才有意思', 'i')]),
        ('你想重玩议会战役。这次先在熟悉的金色原野开，还是换个可选起点再摸索？', 'CITY OFFICIAL FILTER',
         [('留金色原野，那边还有自己想继续学的事', 't'), ('换起点，想看没住过的地方又有哪些人', 'w')]),
    ]),
    ('全火这次拨给哪一栏', '用三种独立的全火去向和它们的后续收益。', [
        ('刚拿到一处全火节点。新增那份全火先给熟练度开塔楼房间，还是给研究学咒语？', 'FLOW PLAY OFFICIAL ACH',
         [('给熟练度，想尽快拿到塔里那个房间位', 'g'), ('给研究，魔导书里有一项我想先用', 'q')]),
        ('当前法力只够勉强维持常用法术。你从研究拨一些给法力，还是先让正在学的咒语完成？', 'FLOW PLAY PAGES',
         [('先多分法力，免得原先能用的咒语断掉', 'y'), ('研究先做完，想把那页尽快翻过去', 'q')]),
        ('水晶花园能给法力，晶体室能增加全火。空房只够放一间，你先做哪个？', 'ROOM TOWER FLOW OFFICIAL',
         [('建水晶花园，手上的法力想先宽裕些', 'f'), ('建晶体室，后面还可以重分全火的去处', 'g')]),
    ]),
    ('塔飞起来之后落到哪', '以浮空、学徒小屋和已实装领域资源作答。', [
        ('塔楼会浮空了，旧落点的资源却快空了。你现在挪塔，还是让学徒先在外面放小屋？', 'OFFICIAL TOWER PLAY ACH',
         [('挪塔，想把下一段经营换到新地方', 'w'), ('放小屋，想先把两边的补给都留住', 'b')]),
        ('学徒只能先造一间小屋。你选靠城的旅店，还是选能把材料收入领域的一带？', 'TOWER CITY OFFICIAL',
         [('靠旅店，想和这座城来往方便一点', 'o'), ('靠材料地，塔的制作栏现在缺材料', 'q')]),
        ('世界图上有一片新的全火地，也有旧塔附近未做完的事。你现在让塔飞过去，还是先留在原地一阵？', 'FLOW TOWER OFFICIAL',
         [('现在搬，想用下一处全火重新安排分配', 'i'), ('先不搬，想把这个地方的事收个尾', 'q')]),
    ]),
    ('魔导书先补哪一页', '用真实书页、研究与七堡取书的抉择。', [
        ('魔导书刚多了一张法术页，学徒页也还差一个咒语。你先读新来的，还是先把旧页学完？', 'PAGES PLAY OFFICIAL',
         [('看新页，想知道里面出现了什么法术', 'w'), ('做完学徒页，一张完整的书页比较好记', 'c')]),
        ('七堡找回的书要交给档案管理员。你交回城里，还是把书留下给自己研究？', 'PAGES ARCHIVE CITY',
         [('交回去，他们托付的事应该有个结果', 'o'), ('留着研究，难得碰到想读的心灵法术', 'p')]),
        ('魔导书里有一个能马上研究的法术，也有一项需要先满足书页上的条件。你现在做哪项？', 'PAGES FLOW ACH',
         [('先研究，今天想先学到一项能用的咒语', 'f'), ('去做书页条件，想看看它之后能开出什么', 't')]),
    ]),
    ('制作栏的材料怎么用', '以本体三类制作和筛选功能留出互换场景。', [
        ('工匠栏已经能做一枚符文。一些材料也能留着做下一个配方，你现在做还是先存？', 'ART OFFICIAL PLAY CN',
         [('现在做，先看看这个效果搭起来怎样', 'i'), ('先存材料，想等另一个配方能配齐', 'y')]),
        ('炼金台有一份已试过的药，也能用掉手头材料去试新搭配。你先做哪种？', 'OFFICIAL PLAY FILTER',
         [('做熟配方，常用的这瓶想先补上', 'q'), ('用来试新搭配，少做一瓶也想看看结果', 'w')]),
        ('塔楼库存多了几份材料。你开精华筛选找缺的那一类，还是点开背包逐个看新材料？', 'FILTER PLAY',
         [('开筛选，想快速对上手头的配方', 'b'), ('逐个看，想记住以后在哪能用到它们', 'p')]),
    ]),
    ('塔楼这一格建设先给谁', '用房间蓝图、已建房间扩展和工坊作具体路径。', [
        ('塔楼刚拿到新房蓝图，旧房也能扩建。你先建新房，还是给旧房加一项功能？', 'ROOM TOWER SETUP',
         [('先做新房，想知道它亮起来之后能干什么', 'i'), ('先扩旧房，手边那项已经用得很顺', 't')]),
        ('带回莱兰的人族兵营蓝图后，塔里只剩一个可用空位。你建兵营，还是建自己的制作间？', 'CITY ROOM ART OFFICIAL',
         [('先建兵营，让莱兰拿到的东西有个去处', 'q'), ('先设制作间，我想把这次的符文或炼金玩起来', 'b')]),
        ('工坊可以添建造工作台来加快修房。你先装工作台，还是先把手头已经计划的下一间房做完？', 'SETUP ROOM PLAY',
         [('先装工作台，今后修房能多省几段时间', 'g'), ('先完成已有的房，想早点开它的功能', 'f')]),
    ]),
    ('今天先去城里看什么', '通过已实装的城市、英雄日志及采集功能问行动取舍。', [
        ('第一次走进七堡，城里有商店也有图书馆的委托。你先翻货单，还是看看这批丢掉的书？', 'CITY ARCHIVE PAGES',
         [('先翻货单，有些材料我找了好几个回合', 'c'), ('先看委托，想知道书怎么从这里不见的', 's')]),
        ('英格里德的故事页刚更新，议会目标也有新进度。你先追她的下一步，还是先翻议会页？', 'CN ACH OFFICIAL',
         [('先看英格里德，她那件自己的事还没完', 's'), ('先看议会，想知道塔楼接下来该做哪件事', 'q')]),
        ('塔楼周围能采植物，也能用工人开采资源。你这回先补精华材料，还是先补工匠一般会用的矿？', 'CN OFFICIAL ART PLAY',
         [('采植物，炼药或制符文时更有材料可选', 'i'), ('补矿，现有的建设和制作都用得上', 'q')]),
    ]),
    ('这份冒险和主线怎么排', '用本体任务、英雄故事以及可选规则问玩家安排。', [
        ('免费英雄 Goberalt 的故事出现了，你原来在做议会目标。现在想先翻哪一页？', 'NEWS ACH',
         [('翻英雄故事，没见过这位角色想先知道他是谁', 'w'), ('先做议会目标，眼下这一段想收个尾', 'q')]),
        ('重玩时有选对手的地方，也能细调难度。你更愿意换不同的议会法师，还是重调资源压力？', 'FILTER SETUP',
         [('换对手，想在故事上看到没碰过的人', 'w'), ('改资源压力，想让塔楼经营的难度合自己节奏', 'r')]),
        ('魔导书里已经亮起法师议会那页。你先读目标，还是先查看塔的学徒名单和当前空位？', 'ACH CN TOWER',
         [('先读目标，想知道这个阶段还有哪些事可做', 'q'), ('先看学徒，几个人该做什么我还在想', 'o')]),
    ]),
    ('第一次有了自己的塔楼', '回看初次获得塔楼、飞行和放下小屋的不同节点。', [
        ('想起刚接过导师的塔楼，你更记得在废墟里看到魔导书，还是终于给塔加上第一个房间？', 'OFFICIAL CN ACH PAGES',
         [('记得魔导书，想起这个故事是从这里开始的', 's'), ('记得新房，塔第一次有了自己选的功能', 'b')]),
        ('塔第一次飞起来时，你更记得它从地面浮起来，还是搬过去后领域终于盖住想要的资源？', 'OFFICIAL FLOW TOWER ACH',
         [('记得浮起来，画面一下就能认出这游戏', 'w'), ('记得到了新地，终于把那项资源接上了', 'b')]),
        ('学徒放好第一座小屋后，你印象深的是那人终于能单独主持一片地方，还是地图上多出的那圈领域？', 'OFFICIAL TOWER CN',
         [('记得学徒，之前带过的角色终于自己做出事', 'o'), ('记得领域，地图第一次能同时管两边', 'g')]),
    ]),
    ('哪段研究最值得回想', '回顾得到节点、翻新书页和重新分配全火。', [
        ('第一次连上全火，你更记得节点本身，还是终于能在面板上重新分配三栏？', 'FLOW CN ACH',
         [('记得节点，第一次靠近才觉得这名字有意思', 'w'), ('记得三栏，几个数字突然能按自己的目标调整', 'r')]),
        ('魔导书哪一刻更有印象，拿到一张新页，还是把一张早就拿到的页都学完？', 'OFFICIAL PAGES PLAY',
         [('拿到新页，点开时不知道会出现哪种咒语', 'i'), ('学完旧页，每个角落终于都有记录', 'c')]),
        ('玩久后全火能同时顾几样了。你更记得研究进度变快，还是塔楼因此多出了房间？', 'FLOW ROOM PLAY',
         [('记得研究，原本等着用的法术终于开了', 'p'), ('记得新房，那个空位来得刚刚好', 'g')]),
    ]),
    ('走到城里，你还记得谁', '用游戏实装城市场景、城市回报和英雄篇章做替换。', [
        ('玩过七堡的找书任务，你更记得回去交书的对话，还是后来才发现它关联魔导书的书页？', 'PAGES ARCHIVE CITY',
         [('记得对话，档案里这件事比预想的复杂', 's'), ('记得书页，才明白支线也能改变研究', 'p')]),
        ('到过莱兰之后，你更记得第一眼看到的城镇，还是关系改善后能带走的塔楼蓝图？', 'CITY OFFICIAL ROOM',
         [('记得街景，回想金色原野第一站就是这儿', 'w'), ('记得蓝图，回塔楼以后还能接着使用', 'g')]),
        ('英雄故事里，你更记得看完英格里德的那页，还是后来遇见的另一位免费英雄 Goberalt？', 'NEWS CN ACH',
         [('记得英格里德，那段结尾像给她之前的事一个交代', 's'), ('记得 Goberalt，后来冒出来这位很意外', 'w')]),
    ]),
    ('这档最想留下什么', '回顾工匠、炼金和塔楼成长收尾。', [
        ('第一次做成符文，你记住的是试出来的效果，还是把它给了哪位一直跟着你的角色？', 'ART PLAY CN',
         [('记得效果，试了几份材料才终于配得上', 'i'), ('记得那个人，他一路上都带着我做的东西', 'o')]),
        ('有过炼金档的话，你更想留着调出的独特配方，还是记住自己怎么在库存里筛到缺的精华？', 'FILTER PLAY OFFICIAL',
         [('留配方，下次想试试还能怎样接着做', 'c'), ('记得筛法，后来找材料比开始顺手多了', 't')]),
        ('回看玩得最长的那档，你更想留住附扩展的塔楼，还是重翻法师议会一路完成的目标？', 'ROOM TOWER ACH',
         [('留塔楼，每间房都有当时修它的原因', 'g'), ('翻议会目标，想记得自己是怎么一步步做完的', 'q')]),
    ]),
]


def authored_slot(number, scene, purpose, rows):
    variants = []
    for index, (key, (prompt, source_keys, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{source_key}' for source_key in source_keys.split()],
            'modes': [],
            'options': [{'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                        for letter, (label, signal) in zip('ABCD', ordered)],
            'design_purpose': purpose,
            'interpretation_boundary': '按 Steam Windows《咒语力量：征服埃欧大陆》正式本体及免费内容体验作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.spellforce-conquest-of-eo', '咒语力量：征服埃欧大陆', ['steam-1581770'],
    'Steam Windows 正式本体（public 19427202）',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=('Steam App 1581770，Windows public 19427202。中文名来自 THQ Nordic 的 Epic 商店成就，Steam 商品用英文标题，有官方简中界面。',
           '使用本体三职业、正式全火和塔楼、议会之路以及 2025 年免费英雄更新。',
           '不使用恶魔、织梦和诺尔资料片独占的制作、国度、挑战或职业。'),
)]
