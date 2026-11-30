"""Investigative choices in the six cases of the original Crimes and Punishments."""

from question_authoring import SIGNALS, pack


PREFIX = 'SCP241260'


def reference(key, title, url, kind, supports, limits):
    return {
        'id': f'{PREFIX}_{key}', 'title': title, 'url': url,
        'kind': kind, 'checked_at': '2026-12-01', 'supports': supports, 'limits': limits,
    }


SOURCES = [
    reference('STEAM', 'Frogwares：Steam 本体简体中文页',
              'https://store.steampowered.com/app/241260/Sherlock_Holmes_Crimes_and_Punishments/?l=schinese', 'publisher',
              ['Steam App 241260，Windows 单人', '六案和可选结论'], '范围为本体六案。'),
    reference('BUILD', 'SteamDB：Frogwares Windows 本体公开构建',
              'https://steamdb.info/app/241260/depots/', 'store_build_history',
              ['2019-10-04 的 public build 4257477'], '与旧低配测试分支和数字书区分。'),
    reference('ZH', 'Frogwares：本体官方简体中文公告',
              'https://store.steampowered.com/news/posts/?appids=241260&enddate=1612944811&feed=steam_community_announcements',
              'developer', ['官方中文题名及简中界面'], '用来核对版本语言。'),
    reference('TOOLS', 'Frogwares 原文：观察、人物肖像、想象和推理空间',
              'https://blog.playstation.com/archive/2014/01/31/new-sherlock-holmes-crimes-punishments-trailer-shows-ps3-ps4-gameplay/',
              'developer', ['可观察人物和现场，使用已收集的线索回应对话', '推理空间、结论和道德评价'],
              '依 PC 本体流程核对这些跨平台共用机制。'),
    reference('CHOICES', 'Frogwares 原文：调查分支和结案选择',
              'https://blog.playstation.com/archive/2014/06/06/new-sherlock-holmes-crimes-punishments-trailer-debuts',
              'developer', ['多找线索能解锁更多推理，结案可选择结论及处理'],
              '只使用游戏内交互。'),
    reference('PLAY', '六案完整 PC 实录', 'https://www.youtube.com/watch?v=DXnuzdxf4Lc',
              'firsthand_gameplay', ['完整本体案件顺序及环境演出'], '不考画面中的暴力细节。'),
    reference('GUIDE', 'GameBoomers 作者实玩：本体六案和 UI', 'https://www.gameboomers.com/wtcheats/pcSs/SH7/SH7.htm',
              'firsthand_gameplay', ['案件地图与互动、贝克街档案和托比、结案回放和案件记录'],
              '依具体案件的 PC 顺序使用；不使用攻略所列实际作案或危险手段。'),
    reference('LOCALE', 'Steam 简中玩家本体实测：推理、结局与案件回放',
              'https://steamcommunity.com/sharedfiles/filedetails/?id=2186447280', 'firsthand_gameplay',
              ['罗马浴场、格兰奇庄园、皇家植物园、半月街', '已确认章节重玩，确认结案前可重选结局',
               '人物肖像、有跳过提示的小游戏、托比和来信'],
              '半月街结案的部分中文说明曾有错位，题中不引用其描述。'),
    reference('BLACK', 'Gamepressure 实玩截图：黑彼得案住处与初始物件',
              'https://www.gamepressure.com/sherlock/inspect-the-crime-scene-at-woodmans-lee/z8685e',
              'firsthand_gameplay', ['小屋的航船铭牌和烟袋、室外脚印'], '场景里只取物件与游戏观察菜单。'),
    reference('SUSPECT', 'Gamepressure 实玩截图：黑彼得案警局线索',
              'https://www.gamepressure.com/sherlock/examine-liam-hurtleys-and-john-neligans-belongings-and-talk-to-t/z66862',
              'firsthand_gameplay', ['奈里根、赫特里及他们的物品'], '题中问查看物件和人物观察的顺序。'),
    reference('RAIL', 'Gamepressure 实玩截图：列车案的站长、电报和轨道',
              'https://www.gamepressure.com/sherlock/inspect-the-scene-and-find-more-information-about-the-vanished-t/zd6869',
              'firsthand_gameplay', ['伊夫舍姆、布里德灵顿等车站调查', '站长肖像、车站电报和车轨痕迹'],
              '不使用铁路破坏或作案的实施线索。'),
    reference('BATH', 'Gamepressure 实玩截图：罗马浴场发掘区',
              'https://www.gamepressure.com/sherlock/search-the-excavation-site/z9687d', 'firsthand_gameplay',
              ['发掘区地图、可调查的神庙文献和地面壁画'], '只用探索点及游戏内图像。'),
    reference('ABBEY', 'Gamepressure 实玩截图：格兰奇庄园餐厅',
              'https://www.gamepressure.com/sherlock/inspect-the-crime-scene-in-the-dining-room/zc6886',
              'firsthand_gameplay', ['餐厅酒杯、酒瓶、现场切换与庄园调查'], '不考现场的暴力细节。'),
    reference('KEW', 'Gamepressure 实玩截图：皇家植物园的花房与员工区',
              'https://www.gamepressure.com/sherlock/inspect-kew-gardens-staff-buildings-and-gather-information-on-mo/zc688f',
              'firsthand_gameplay', ['员工肖像、温室、留声机、员工桌、回住所翻百科书架'],
              '说法以已到当前调查阶段为条件。'),
    reference('TOBY', 'Gamepressure 实玩截图：切换托比追踪虚拟气味',
              'https://www.gamepressure.com/sherlock/use-toby-to-track-the-strange-scent-from-the-laboratory/z76890',
              'firsthand_gameplay', ['皇家植物园的托比视角、气味路线和埋藏瓶子'], '只取电子游戏的视角与追踪画面。'),
    reference('TIME', 'Gamepressure 实玩截图：皇家植物园的录音和时间线',
              'https://www.gamepressure.com/sherlock/set-out-the-timeline-of-the-murder-at-kew-gardens/zc6895',
              'firsthand_gameplay', ['留声机录音、让时间线重演、比较不同人物时间'], '不提供解谜标准答案。'),
    reference('HALF', 'Gamepressure 实玩截图：半月街证人和涉案饰品',
              'https://www.gamepressure.com/sherlock/a-half-moon-walk/zf6898', 'firsthand_gameplay',
              ['半月街对话和物件、小巷重演、莱顿在苏格兰场、古手镯'], '沿章节的独立截图核对地点和物件。'),
    reference('ARCH', 'Gamepressure 实玩截图：半月街手镯的档案线索',
              'https://www.gamepressure.com/sherlock/investigate-the-ancient-bracelet-and-find-out-how-it-could-have-/za689c',
              'firsthand_gameplay', ['贝克街书架百科和旧报纸、可去当铺检查物件'], '只取游戏内调查顺序与地点。'),
]


SLOTS = [
    ('黑彼得案的第一趟调查', '区分靠现场位置、物件来源或人物进入同一案件。', [
        ('黑彼得的小屋能进了，外面又亮起足迹提示。你在门口会先做什么？',
         'BLACK GUIDE TOOLS', [('先查脚印，看小屋外还有什么线索', 'w'), ('先进小屋，从屋里的陈设查起', 'p')]),
        ('小屋里，墙上船名牌和桌上的烟袋都能看。黑彼得这条线你先拿哪件开头？',
         'BLACK GUIDE', [('先看船名牌，追一追他以前的船', 's'), ('先翻烟袋，从桌上那点细节查起', 'p')]),
        ('苏格兰场里，奈里根能问，随身物品也能检查。你会先点哪边？',
         'SUSPECT TOOLS', [('先找奈里根说话，听听他自己的话', 'r'), ('先翻他的东西，再带着疑问去问', 'p')]),
    ]),
    ('失踪列车的车站', '区分从记录、证词和场景入手。', [
        ('伊夫舍姆站里，电报和站长都能查看。列车刚失踪，你想先看哪边？',
         'RAIL GUIDE', [('先看电报，弄清车站收到过什么', 'p'), ('先去问站长，听他怎么讲列车那晚的事', 'r')]),
        ('你在查失踪列车，已经能去布里德灵顿。伊夫舍姆轨道边还有痕迹没看，你会先去哪儿？',
         'RAIL GUIDE', [('先留在伊夫舍姆，把轨道边走一遍', 'q'), ('从地图去布里德灵顿，问问另一站', 'w')]),
        ('切斯特菲尔德站，眼前的站长能问，车站外也能逛。出了车厢之后，你先做哪件？',
         'RAIL GUIDE', [('先跟站长说话，听听他的版本', 'r'), ('先看站外的轨道和空地', 'w')]),
    ]),
    ('罗马浴场和发掘区', '区分了解遗迹背景、亲试机关和调查进度。', [
        ('罗马浴场的发掘区开了。现场有标着区域的地图，桌上有神庙文献。你先翻哪样？',
         'BATH GUIDE', [('先看地图，弄清各片遗迹怎么连', 'y'), ('先读文献，知道自己要找的是哪座神庙', 's')]),
        ('进罗马浴场的发掘区，你能先去看地面壁画，也能先进屋找发掘资料。你走哪边？',
         'BATH GUIDE', [('先去看壁画，看看遗迹里画了什么', 'a'), ('先进屋读资料，从记录里找调查方向', 'p')]),
        ('罗马浴场后面的绳桥小游戏又失手了。游戏已经允许跳过，你接下来怎么做？',
         'LOCALE GUIDE', [('再试一次，自己把这段过掉', 't'), ('跳过绳桥，把时间留给后面的调查', 's')]),
    ]),
    ('格兰奇庄园的线索', '区分顺着物件查、听人的说法和处理结案选项。', [
        ('格兰奇庄园已开两处调查点，餐厅的酒杯和夫人的房间。你会先往哪边？',
         'ABBEY GUIDE', [('先查餐厅，看看几只杯子有什么差别', 'p'), ('先见夫人，听她怎么讲昨晚的事', 'r')]),
        ('格兰奇庄园的餐桌上有几个酒杯、醒酒器和酒瓶。你第一眼想仔细查哪样？',
         'ABBEY GUIDE', [('逐个看酒杯，找几只杯子的差异', 'f'), ('先看整套酒具，看看它们和杯子怎么摆的', 'y')]),
        ('格兰奇庄园案推到克罗克船长的结局，两个处理选项都亮了。你会怎么收尾？',
         'LOCALE GUIDE CHOICES', [('把船长交给警方，由他们处理', 'q'), ('宽免船长，把他的处境也算进去', 'r')]),
    ]),
    ('皇家植物园的几扇门', '区分去花房访谈、查看工作区和用已开的记录查证。', [
        ('皇家植物园里，花房的阿尔伯特可以问，种子房的怀特小姐也在。你先听谁？',
         'KEW GUIDE', [('先问阿尔伯特，听他怎么说父亲的事', 'r'), ('先问怀特小姐，从失踪植物查起', 'p')]),
        ('在皇家植物园的实验室，两只留声机滚筒放着，工作台也能查。你会先做什么？',
         'KEW GUIDE', [('先播放录音，听听之前留下的话', 's'), ('先把工作台查一遍，找刚被动过的东西', 'p')]),
        ('皇家植物园查到后半段，可重听那段留声机录音，也可以去花房找雷斯垂德排时间线。你先做哪件？',
         'TIME KEW', [('先把录音听一遍，确认怀特的说法', 'r'), ('先去排时间线，看几个人的记录哪里对得上', 'y')]),
    ]),
    ('半月街证词和线索', '区分先走现场、先听证人和先带物证去查。', [
        ('马罗警员就在半月街，旁边的小巷也能查。第一次到这儿，你先做什么？',
         'HALF GUIDE', [('先找马罗，听听他看到了什么', 'r'), ('先沿巷子看看，再带着现场印象去问', 'w')]),
        ('维金斯来找福尔摩斯，说莱顿被关在苏格兰场。等苏格兰场和半月街都能去时，你先去哪？',
         'HALF GUIDE PLAY', [('先去警局见莱顿，听他的说法', 'r'), ('先回半月街，看看现场能补出什么', 'p')]),
        ('半月街的手镯来历查到了。贝克街还有篇旧报纸，当铺也已经能去。你先查哪边？',
         'ARCH HALF GUIDE', [('先翻旧报纸，把以前那桩事弄明白', 's'), ('先去当铺，亲自看那里还留着什么', 'w')]),
    ]),
    ('推理空间已有一条线', '区分验证另一种可选解释和保留尚能验证的调查方向。', [
        ('黑彼得案的奈里根和赫特里两条结论都点亮了。还能继续查时，你想先看哪边？',
         'SUSPECT LOCALE TOOLS', [('先从推理空间切过去，看看两条线靠什么成立', 'p'), ('先留在现场，把没看过的物件补齐', 'c')]),
        ('格兰奇庄园的三只杯子同一组线索能推出两人或三人喝酒。你更想怎样核对？',
         'ABBEY GUIDE TOOLS', [('切换推理选项，对照结论怎么变', 'i'), ('回到酒杯边，再看看那只杯里的差异', 'f')]),
        ('皇家植物园已能把哈米什和不同人的时间线相连。你会先对哪一个人的时间？',
         'TIME TOOLS LOCALE', [('先对阿尔伯特，看他和哈米什的时间在哪儿重合', 'y'), ('先对怀特，验证听到的证词和钟点', 'p')]),
    ]),
    ('接受决定前的最后一刻', '区分当场完成、延后补查和验证另一种收尾。', [
        ('黑彼得案看完结案短片，屏幕上能接受决定，也能重放结局。你会点哪个？',
         'GUIDE LOCALE CHOICES', [('接受决定，把这次做出的判断保留下来', 'r'), ('重放结局，回去看看另一种处理会怎样', 'i')]),
        ('失踪列车案到结案菜单，已找到一条能交代经过的结论，还能返回调查。你会怎么收尾？',
         'GUIDE LOCALE', [('接着做处理选择，完成这次查案', 'q'), ('先回去，再看看还有哪条证据没进推理空间', 'p')]),
        ('半月街结算还没接受决定。你可以看线索总数，也能重放结局改选择。你先用哪项？',
         'GUIDE LOCALE', [('先看总数，确认还有多少线索没查到', 'c'), ('先重放，看看另一种决定怎么收尾', 'i')]),
    ]),
    ('记住的搭档', '区分角色互动、共同探索和视角变化。', [
        ('去乡间查失踪列车前，贝克街那一小段你还记得吗？哪一幕想再看一次？',
         'GUIDE LOCALE PLAY', [('出发前先蹲下来摸摸托比', 'h'), ('华生劝福尔摩斯去乡间休息的对话', 'r')]),
        ('皇家植物园要用托比时，你既回贝克街接过它，也亲自切到它的视角。更喜欢哪段？',
         'TOBY GUIDE', [('在贝克街喊上托比，一起从家出门', 'h'), ('切到托比视角，跟着气味走进花房外的小路', 'w')]),
        ('你玩过罗马浴场那段华生检查福尔摩斯，也走过两人一起开的神庙迷宫。更想重温哪段？',
         'GUIDE LOCALE PLAY', [('看华生刚发现福尔摩斯不对劲时的反应', 'r'), ('在迷宫里换着操作两个人，让机关配合起来', 'y')]),
    ]),
    ('不同的调查手感', '区分观察人物、观察地方和验证一次现场判断。', [
        ('在黑彼得案，你用过观察能力看足迹，也做过奈里根的人物肖像。哪件事更有侦探感？',
         'BLACK SUSPECT TOOLS', [('路过时自己留意到鞋印留下的细节', 'w'), ('看一个人的细节拼成一张人物肖像', 'p')]),
        ('你问过伊夫舍姆的站长，也看过车站电报。回想列车案，哪种发现让你更满意？',
         'RAIL TOOLS', [('听站长说到另一站，案子一下有了新方向', 'r'), ('从电报这样的旧物读出列车经过的线索', 'c')]),
        ('皇家植物园里，你既看过花房，也在时间线里点过重演。哪种画面最想回去看？',
         'KEW TIME', [('沿玻璃温室再逛一遍看看陈列', 'a'), ('重播自己排好的经过，看前后能不能接上', 'f')]),
    ]),
    ('从书架到随身物件', '区分找齐记录、验证眼前证据和留意住处陈设。', [
        ('格兰奇庄园开场，在贝克街能读探长的信，也能翻过来看纹章。你记得哪一点？',
         'GUIDE PLAY', [('记得信里那几句请福尔摩斯过去的话', 's'), ('记得把信翻过来，自己认出纹章的那一刻', 'p')]),
        ('皇家植物园查过邓恩，也在贝克街的百科分类里查过罕见植物。最想回看哪类资料？',
         'KEW GUIDE', [('回花园重看员工和工作区的东西', 'r'), ('回贝克街重翻百科里那页植物条目', 'c')]),
        ('玩到后面的案子，回贝克街既能看看旧案留下的纪念品，也会收到跟前案有关的信。你会先停在哪儿？',
         'GUIDE LOCALE', [('看看旧案的纪念品，让以前去过的地方浮现出来', 'c'), ('先读信，看看上一个案子后来怎么样了', 's')]),
    ]),
    ('六案之后的回看', '区分重看推理、找另一种道德决定和回到喜欢的叙事。', [
        ('通关后能单独重开一案。黑彼得的船员线和失踪列车的几座站，你更想重走哪段？',
         'GUIDE LOCALE PLAY', [('重开黑彼得案，看看航海日志和人物怎么接上', 's'), ('重开列车案，把几站重新走一遍', 'w')]),
        ('你留着格兰奇庄园的原结局，也能重开试一次船长的另一种处理。回看时更想做什么？',
         'GUIDE LOCALE CHOICES', [('翻案件记录，认一认自己第一次作的选择', 'r'), ('重开庄园案，试另一种处理后会发生什么', 'i')]),
        ('重开半月街前，你更想补上当时漏掉的物证，还是重新听一遍维金斯来请求帮忙的开场？',
         'HALF GUIDE LOCALE', [('补上漏掉的物证，再看推理空间多了什么', 'c'), ('重看维金斯开口的场景，记起自己为什么接案', 'r')]),
    ]),
]


def authored_slot(number, scene, design_purpose, rows):
    variants = []
    for index, (key, (prompt, references, choices)) in enumerate(zip(('V1', 'ALT1', 'ALT2'), rows, strict=True)):
        offset = (number + index - 1) % len(choices)
        ordered = choices[offset:] + choices[:offset]
        variants.append({
            'key': key,
            'text': prompt,
            'scene': scene,
            'question_type': 'situational_action' if number <= 8 else 'experience_reflection',
            'source_ids': [f'{PREFIX}_{reference_key}' for reference_key in references.split()],
            'modes': [],
            'options': [
                {'id': letter, 'label': label, 'signal': SIGNALS[signal]}
                for letter, (label, signal) in zip('ABCD', ordered)
            ],
            'design_purpose': design_purpose,
            'interpretation_boundary': '按自己玩过的这一案件和已解锁的游戏选项作答。',
        })
    return {'number': number, 'scene': scene, 'variants': variants}


PACKS = [pack(
    'native.sherlock-crimes-punishments-pc', '福尔摩斯：罪与罚', ['steam-241260'],
    'Windows 本体 · 六案单人',
    [authored_slot(number, *row) for number, row in enumerate(SLOTS, 1)],
    notes=(
        'Steam App 241260，Windows 公开 build 4257477，使用官方简体中文本体。',
        '范围为本体六案，不包括《恶魔之女》《第一章》、小说原文和数字画册。',
        '可选操作按已经解锁的地点、证词或菜单描述；接受结案前的回放与通关后的章节重开是不同功能。',
    ),
)]
