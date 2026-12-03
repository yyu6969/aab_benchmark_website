"""Prepare the cited Harbor records for the public evidence viewer."""
import hashlib
import json
import re
import shutil

from import_agent_runs import CREDENTIAL, REDACTED

# Reviewed pixel bounds on the exact frames, excluding unrelated chart or roster details.
SCREENSHOT_CROPS = {
    "11bc114417a59e7ffd965135c28c5a147e89a189effe358993e20ca280c54ff6": (291, 448, 1035, 490),
    "0624922cf1d7276a30ba4d8bb38c18dabf54959f49c53a69a3fb17f1298191dd": (282, 198, 426, 435),
    "dea4cc1f53d0c2844428fd6b06c4aeedef37cfddf16f793dfcfa9cf19b99b0d8": (309, 489, 1148, 785),
    "ede474c1883b97bdf6300cc0c77b25b6912069827162ee46ec3c4991d7bbd4e6": (284, 545, 1020, 642),
    "cadf6a1eddbd1f9a17afd2f7372f80a977ff1241b777fdade406cbea91eca00f": (284, 328, 1020, 625),
    "f33308c82bf9d75ca67d3c49b2975317a6f9e036697968444f3fd2112e5e98f4": (285, 238, 1020, 624),
    "ac2008454322cc20e0e32260b310084b3a97420d440858d5960150767798e979": (87, 157, 1375, 780),
    "6e12d577345a17feb3b1c47cf39cf43a7677ea47348cc92503da701d56e91545": (548, 105, 787, 159),
    "7566b0709ce4407a51df75f5c5e52bb0d9ed79b98de2ded123f1af63beb78441": (384, 162, 944, 704),
    "03adea99c830c6507eef25448d6e14e58fe497f300e9c75ae2269471d85f0677": (401, 310, 936, 681),
    "c92a337c4e05315d23279cd2be795448ecc405a3b8aa4d7f16256a41665da677": (412, 235, 600, 634),
    "19c85c731c4508c233e78b71a1b5c876fd366a616df1ffa05622399e136a2a90": (421, 306, 686, 558),
    "220b8f0eb2e6902690e595ee4709dbaf442e6830beb1379b341b0ff39c2237ee": (421, 53, 690, 150),
    "f378e8d0312fa4cbb40af032acff5e568c4c153529b20f2a1c9334e59237d1e9": (386, 166, 944, 435),
    "da2b05aeca17dabb22143479ab3f36d518bba12beb1a4679f8d6ead3f7d70654": (510, 0, 1748, 216),
    "ee1dd52ae5f30d96e4c7c3014657c45ed999b25214c8e0d544b3e5ea538e6c43": (473, 106, 1238, 247),
    # Salesforce registration fields and application views, excluding browser session URLs.
    "91d34b24342179fdf714247ef4b08d74bc71eb54c1b7497b9580762f926e1cd1": (0, 105, 1400, 788),
    "b2add234515cb5e1b7a7a34b50880e68b4a4daad6548d3f00498a2a96f424a0b": (495, 286, 799, 355),
    "20657120f72e0929180d7aad77664920fa5fa31b1c15506de0ca984110b2e245": (492, 145, 814, 489),
    "4e63bcba80e4ab3318459d75347860921691dcb82e628b927fa5b4a1021b9a08": (385, 350, 905, 550),
    "d6d4bbf0277575644bc870b9c655718eae64703d3bc99e253de6873543cddaec": (348, 138, 1000, 249),
    "9f82915c9163a233c14e9f131a1d4a988cd6f24c9f547fde868c61b578eeeb9d": (0, 96, 1280, 720),
    "7d9a6eb7e4cf879cc76c8401e0511a6d72a5770d8e76d0be4aef199f3e0cbe9f": (0, 96, 1280, 720),
    "f2d875b5da63f47360b73c9568315f54279a3ab3c9f7462c5bdd3493cf92a4ee": (0, 96, 1280, 720),
    "2e18a9b6229901905ef25e760a12a525fee3d0716ddabb7753d4367f483563aa": (0, 96, 1280, 720),
    "2598360b35a16de41dcf483aecd786a71904750195ecb69245ce28338e4be948": (0, 96, 1280, 720),
    "b5332d41b4dddc75b38f4e1a5fcf778fa8dd41eeb01db254724b075a70a14608": (0, 96, 1280, 720),
    # Reviewed transcript and video trial frames.
    "1c577d8c39965804727610051eed625513b4fbd6f41d93f4197e19da478321d5": (304, 524, 1128, 777),
    "b38721ee34a3591cb276d823dd3f361063db83c9eaa7075cfaf5c1655a3fdd2d": (287, 228, 1017, 667),
    "cb0bd8619df1730e5b1c5cbc956f87a4134026cb8c1f192c0faedad246f28f03": (281, 459, 1027, 707),
    "20cfd7d567e9dd01f4f7d5def91037a7027906c7d0933bdeea1ce341289398c1": (445, 278, 1370, 741),
    "9bf707d1fa7934903ce673175fdfc7a8e5668a844914fea4e59d0e5afd60c426": (377, 162, 938, 703),
    "e5fb17b1e9ec853d20ab6f147261231dcf677bf2a3c0d4691476831f9c8aa0a1": (386, 185, 938, 707),
    "367f6ccbc5ac6521fc5888131e4d861b1218b3d8b5c2f0e6fab88efdbba1a3a9": (79, 221, 1179, 561),
    "1f2c0b95519c2cc3cd20b1f9348d56c8042e29f112ff8f8b83f3c1fb37efea73": (406, 155, 1239, 489),
    "e715e31e81afa89a010501689d4f7ab2d3bffed1368c02b2b17bf98192436086": (386, 159, 931, 694),
    "ff1dad5d20e4cb99b9f6791cb5cfbf2db08539ebc8e5021ba7241ebf67ef851d": (406, 225, 1239, 644),
    "e92121b2f129a5cdb4adbfb5d093ec271104704daa08f565271717d1feb1d9cb": (386, 165, 931, 703),
    "464302e6ee9af125c1cd1f136aca97830df4006fc2bcae4621b0fab582d35b1f": (386, 159, 931, 700),
    "373b24723669feabc89c4eeee5e89bb41b7f0c071390112d5dbec8d397e4980f": (386, 142, 931, 707),
    "1fe13df07ddce2f624a7e5d7cab819ad157427d36e31353dce52936b5c315338": (386, 159, 931, 697),
    "6879d9ea1bff056026a8ae3f431566ad08d9a3743fa0a97d00f6481f6c461766": (363, 423, 931, 710),
    "532b4cff6120d7d332107f6fece6c5c63825374c9647a2b4c0013e6114f1620f": (406, 149, 1235, 637),
    "73face38192915d72f4f228552d9b151386585b283674e44a34ff62b48f15efd": (410, 423, 1239, 697),
    "5cb9776fdbf64389a9ecbe5f92a049b762d4a812794c91393711787e1f57952f": (403, 201, 1239, 591),
    "7f8e0d884b992c472670672c1b41d01b39cbce866e9f9aeecc38e3e4d962951f": (386, 165, 931, 707),
    "d867baa075531864fd17e58f4ee456f3285d7b4b7c0420b71e563b51f78a1935": (406, 152, 1235, 644),
    "a46cf48586594c3a88a57820424c48cfa3ed07014306969dde7cf1dbd95fadbe": (360, 168, 743, 327),
    "4b52adb1079dc55d9fa3bfc7f0cd7dcf00935e5d9895c48ffcce06c10212be6d": (462, 109, 928, 231),
    "45f60745c2865a03128951e9d6c924a903123946f564dafecc3a3d8c21f3e956": (459, 106, 783, 277),
    "1079619891b80b01aba8678c73aa5ee8c28ff710b8ef22655747bfd95fe6e3ee": (433, 208, 898, 532),
    "880d3ffe36ad9f5e4492eea95e9ed37eb8a18da3db3547fff796e7ed76a408a8": (58, 116, 1388, 571),
    "38ac856dfe53cd58e5090265839b9cb9a6319f27bab977879733915c7715ffa3": (482, 353, 839, 561),
    "f736f650c4c1073357f6a820cbf5bee289d3249a4ab4c0150bf81b223ff4aedc": (489, 228, 832, 340),
    "04e919f69fef9c68bd125f0669435ae91a60c093244a12be30cbafb9d22168fd": (198, 139, 902, 337),
    "1c034b99cbe413295ca03df93c4afd94b773a7f70a06db82d9044d739ae5e6d8": (53, 109, 1268, 472),
    "14100da55c6279291931bbbed66dd1a8b686902652aec5089439896f2caedd7f": (58, 116, 1388, 687),
    "79c6d35682ca6dd9e5720b6ecd87ffbbb00f4e284eb5f2f7b1692d5210d5049d": (482, 353, 839, 565),
    "c3222d27d43ba2a6441709451d8ac4a1483d1e369b935ae36641c517eaa59a86": (211, 132, 1258, 637),
    "3820b488d26fab10c84e12e617b6337126fa17bffd5254f29a14ed27b3a3c817": (357, 139, 859, 327),
    "759121c0443454d89551726b5ab1b88498a76ca167644c1b644de2f44bb2cd99": (489, 225, 832, 353),
    "79310a70223ccfb44ce2b2c056c1eaa42871b5fc2960c32f7d6dac4abc48342c": (53, 112, 1268, 373),
    "61349bfe0d31a5687139abc55cfde5b068ff42a413cf2b1046fddf3800d6c01c": (492, 205, 836, 357),
    "a9c56fa922c3410453f085dc42b4f97febdae91031229c2fe9b23409b17a3724": (486, 109, 836, 492),
    "2597e6b078498957551344f48daefa1fd8b8e511568e68a7be1a4d691da4a3f5": (446, 119, 661, 713),
}


def screenshot(record, verifier, folder):
    path = record["data"]
    if not re.fullmatch(r"(?:final-screen|recorded-screenshots/pi_\d+_\d+)\.jpg", path):
        raise ValueError(f"Invalid screenshot path for {record['id']}")
    source = verifier / path
    if folder.parent.name in {"complete-sign-clinical-note", "update-class-gradebook", "sales-leads-revenue-dashboards"}:
        crop = SCREENSHOT_CROPS.get(hashlib.sha256(source.read_bytes()).hexdigest())
        if crop is None:
            return {"availability": "This frame needs a public crop."}
        from PIL import Image
        name = source.stem + "-crop.png"
        with Image.open(source) as frame:
            frame.crop(crop).save(folder / name)
        return {"file": name, "cropped": True}
    shutil.copyfile(source, folder / source.name)
    return {"file": source.name}


EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}")
PRIVATE_VALUE = re.compile(
    r"(://[^/\s:@]+:)[^\s@/]+(@)|(/devtools/page/)[a-f\d]{20,}", re.I
)


def public_text(text, slug, tool=False):
    # Preserve the operation around connection credentials; never export their values.
    text = PRIVATE_VALUE.sub(lambda m: (m[1] + REDACTED + m[2]) if m[1] else m[3] + REDACTED, text)
    if tool:
        # The MySQL CLI accepts a password attached directly to its short option.
        text = re.sub(r"(\b(?:mysql|mariadb)\b[^\n;|&]*?\s-p)(?:'[^']*'|\"[^\"]*\"|[^\s;|&]+)",
                      lambda m: m[1] + REDACTED, text)
        lines = text.splitlines(keepends=True)
        for i, line in enumerate(lines):
            # A URI password above was already removed; still check the rest of the line.
            if CREDENTIAL.search(re.sub(r"://[^/\s:]+:\[redacted\]@", "://", line)):
                lines[i] = REDACTED + ("\n" if line.endswith("\n") else "")
        text = "".join(lines)
    if slug == "update-class-gradebook":
        roster = re.findall(r"\b([a-z-]+)\.([a-z-]+)\d*@organize\.school\b", text, re.I)
        roster += re.findall(r"^([a-z-]+)\.([a-z-]+)\d*\t", text, re.I | re.M)
        text = EMAIL.sub(REDACTED, text)
        for first, last in set(roster):
            if (first.lower(), last.lower()) != ("casey", "boehm"):
                text = re.sub(rf"\b(?:{re.escape(first)}|{re.escape(last)})\b", REDACTED, text, flags=re.I)
    if slug == "reconcile-business-bank-account":
        text = re.sub(r'(?i)(\baccount\s+|\bacct#\s*|\bnumber=\\?")(\d{6,})(\d{4})\b', r"\1[redacted]\3", text)
    return text


def public_fields(value, slug):
    if isinstance(value, dict):
        return {k: REDACTED if CREDENTIAL.search(k) else public_fields(v, slug) for k, v in value.items()}
    if isinstance(value, list):
        return [public_fields(v, slug) for v in value]
    return public_text(value, slug, tool=True) if isinstance(value, str) else value


def observation(record, verifier, folder):
    key, source = record["id"], record["source"]
    slug = folder.parent.name
    if source == "recorded_screenshot" or record.get("view") == "screen":
        kind = "screenshots"
        label = f'Screenshot · step {record["pi_step"]}' if "pi_step" in record else "Final screenshot"
    elif source == "trajectory":
        kind = "tools"
        step = re.fullmatch(r"obs_step_(\d+)_p\d+", key)
        if not step:
            raise ValueError(f"Unexpected trajectory citation: {key}")
        label = "Step " + step[1]
    elif source == "live_environment":
        kind = "environment"
        label = record["view"].replace("_", " ").capitalize()
    else:
        raise ValueError(f"Unknown evidence source: {source}")
    if record.get("pages", 1) > 1:
        label += f' · page {record["page"]} of {record["pages"]}'
    item = {"kind": kind, "source": source, "label": label,
            "record_sha256": hashlib.sha256(json.dumps(record, sort_keys=True).encode()).hexdigest()}
    if kind == "environment" and record["view"] == "run_python_check":
        item["label"] = "Python check " + key.removeprefix("obs_code_").lstrip("0")
        item["python_check"] = public_fields({k: record[k] for k in ("purpose", "code", "tables")}, slug)
        item["record"] = public_fields(record["data"], slug)
        return item
    if kind == "environment":
        item["inspection"] = {"view": record["view"], "page": record["page"]}
    if not record["ok"]:
        item["availability"] = "The inspection was unsuccessful."
    elif kind == "screenshots":
        item.update(screenshot(record, verifier, folder))
    elif kind == "tools" and record.get("pages", 1) == 1:
        step = json.loads(record["data"])
        item["record"] = {k: public_fields(step[k], slug) for k in
                          ("step", "timestamp", "status", "tool_calls", "results") if k in step}
        if step["tool_calls"]:
            item["label"] += " · " + ", ".join(c["function_name"] for c in step["tool_calls"])
    else:
        # Multi-page observations can cut through JSON strings. Keep the actual cited page.
        raw = public_text(record["data"], slug, tool=kind == "tools")
        if record.get("pages", 1) == 1:
            try:
                raw = json.loads(raw)
            except ValueError:
                pass  # Plain-text outputs include tables, CSV and TSV.
        item["record"] = raw
    return item
