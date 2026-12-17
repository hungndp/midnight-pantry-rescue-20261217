"""Write the midnight pantry recipe card (gate: 1-1000 characters)."""

import os
from pathlib import Path

ENTRY = """午夜金枪鱼蒜辣意面（1人，10分钟）
食材：干意面90克、水900克、盐9克；油浸金枪鱼80克（沥干，留油）；橄榄油共15克、面包糠15克；蒜末8克、辣椒碎2克、番茄膏15克、冷冻豌豆50克；柠檬汁8克、鱼露或生抽3克、黑胡椒1克。
比例：面∶煮面水＝1∶10，盐为水重1%；油∶面包糠＝1∶1；酱汁靠60克面汤乳化，不加奶油。
1.水沸加盐下面，按包装时间少煮1分钟；最后2分钟加豌豆。捞面前留面汤120克。
2.煮面同时：平底锅中火放油7克，炒面包糠2—3分钟至金黄酥脆，盛出。余油8克小火炒蒜、辣椒30秒，勿焦；加番茄膏炒90秒至砖红色、油边发亮。
3.面与豌豆入锅，加面汤60克，大火抛炒60—90秒至酱汁裹面、锅底只剩薄亮一层；太干每次补面汤15克。
4.关火，拌入金枪鱼（大块别碾碎）、柠檬汁、鱼露、黑胡椒，静置30秒；装盘撒酥脆面包糠。
秘诀：番茄膏先炒透去生酸，面汤淀粉把油和柠檬汁乳化成酱；金枪鱼离火拌才不腥不柴，面包糠最后放才脆。
时间线：0分钟烧水备料，3分钟下面，4分钟炒面包糠，6分钟炒蒜辣番茄膏，8分钟面入锅乳化，10分钟关火拌鱼装盘；全程一锅一平底锅，困倦时也不乱。
判断标准：意面咬开中心只剩细白芯即捞；蒜呈淡金色立刻下番茄膏，深褐必苦；酱汁能挂住面条、锅底无水洼才算乳化成功。面包糠加一小撮盐和柠檬皮屑更香，但别与酱汁同放。
风味变体：加酸豆10克或橄榄20克增咸鲜，此时鱼露减至0克；加烟熏辣椒粉1克更暖；素食版用鹰嘴豆80克加营养酵母5克。两人份所有食材翻倍，面汤先加90克、再按15克递增，锅太小分两次抛炒。
替换：无金枪鱼用罐头豆80克或煎蛋1个；无豌豆用玉米50克；无柠檬用白醋5克；怕辣辣椒减至1克。太咸不再加盐并补面汤30克，太油下次沥鱼更干、油减5克；太酸补糖2克，太淡先加柠檬汁3克再考虑盐。罐头开封后冷藏，剩菜2小时内入冰箱、24小时内吃完并彻底加热。
困倦防错：下锅前把蒜、辣椒、番茄膏、柠檬汁按顺序摆好；面汤杯放在灶边，捞面后先确认留汤再倒水。油锅冒烟先离火10秒再下蒜；没有意面可用挂面90克（少煮30秒）或方便面饼80克（调料包只用三分之一，盐减至3克）。想更饱加罐头豆50克，想更清爽豌豆增至80克、油减至10克。"""


def validate(text: str) -> None:
    if not text.strip():
        raise ValueError("entry is only whitespace")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry is {len(text)} characters, gate is 1-1000")
    text.encode("utf-8")
    # Ratio arithmetic: 90 g pasta : 900 g water = 1:10, salt 9 g = 1% of water,
    # oil split 7 g + 8 g = 15 g total, matching the 15 g breadcrumbs (1:1).
    assert 900 == 90 * 10 and 9 * 100 == 900 and 7 + 8 == 15
    if len(text.splitlines()) < 5:
        raise ValueError("recipe card must be laid out across several lines")
    for marker in ("食材：", "比例：", "秘诀：", "金枪鱼80克"):
        if marker not in text:
            raise ValueError(f"missing required card element: {marker}")


def output_path() -> Path:
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    return Path(directory) / "entry.txt"


def main() -> None:
    validate(ENTRY)
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY, encoding="utf-8")
    readback = path.read_text(encoding="utf-8")
    if readback != ENTRY:
        raise RuntimeError("readback does not match entry text")
    validate(readback)
    print(f"wrote {len(readback)} characters to {path}")


if __name__ == "__main__":
    main()
