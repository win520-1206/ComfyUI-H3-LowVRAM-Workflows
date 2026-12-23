# 镜头模板 / Shot templates

以下均按 124 帧、24 fps 编写，供改写使用，尚未逐条生成验收。复制整段英文，替换主体、动作、声源和时间。图像模式需同步上传相符的素材。

## 人物近景 / Portrait · T2V

```text
integrated_multimodal_description: [Shot 1] A continuous 5.17-second close-up of an adult watchmaker at a bench. A soft lamp lights the left side of her face. She raises her eyes from a brass gear, pauses, then gives a small smile. The camera holds still and the gear stays in the lower foreground.
overall_soundscape: A mechanical clock ticks in the room. Her sleeve brushes the bench.
non_diegetic_music: N/A
```

## 风景 / Landscape · T2V

```text
integrated_multimodal_description: [Shot 1] A 5.17-second wide shot of a mountain lake at dawn. The camera drifts slowly forward past wet reeds. A small ring of ripples widens across the reflection of the snowy ridge.
overall_soundscape: Water laps close to the camera. Two distant bird calls echo across the lake.
non_diegetic_music: N/A
```

## 动作 / Motion · T2V

```text
integrated_multimodal_description: [Shot 1] A fixed 5.17-second full-body shot of an adult tennis player on a clay court. She takes two short steps left, plants her left foot, swings the racket through a forehand and settles back into a balanced stance. Her feet and the racket remain in view.
overall_soundscape: Shoes scrape on clay, followed by a single sharp impact and a short breath.
non_diegetic_music: N/A
```

## 中文对白 / Mandarin dialogue · T2V

```text
integrated_multimodal_description: [Shot 1] A continuous 5.17-second medium close-up of an adult ceramic artist in a sunlit studio. He looks directly at the camera. From 0.6 to 3.8 seconds he says in warm, clear Mandarin, “你好，欢迎来到我的工作室。” His lips stay visible. He smiles after speaking.
overall_soundscape: One close male voice, quiet room tone and faint wind outside the window.
non_diegetic_music: N/A
```

## 产品 / Product · I2V

```text
For the target video, at 0.00 seconds into the target video, <Picture 1> (from [Shot 1]) is fully referenced.

integrated_multimodal_description: [Shot 1] Starting from the exact blue ceramic cup in <Picture 1>, the camera moves slowly to the right over 5.17 seconds. A window reflection moves along the glaze. The cup remains still on the oak table and its handle stays on the right.
overall_soundscape: A quiet room with rain tapping against the window.
non_diegetic_music: N/A
```

## 动画 / Animation · T2V

```text
integrated_multimodal_description: [Shot 1] A 5.17-second hand-drawn watercolor animation. A small paper sailboat crosses a puddle beneath a red umbrella. The low camera follows the boat as a raindrop rocks the hull and the folded sail catches a breeze.
overall_soundscape: Light rain and a tiny splash.
non_diegetic_music: Three soft plucked notes at the end.
```

## 首尾帧 / First and last frames · FL2V

```text
How the reference pictures align with the target video — Picture 1 (from Shot 1) aligns with the 0.00-second mark of the target video; Picture 2 (from Shot 1) aligns with the 5.17-second mark of the target video.

integrated_multimodal_description: [Shot 1] A locked shot opens on the closed wooden box in <Picture 1>. A brass latch lifts, the lid rotates slowly on its rear hinges, then settles into the open position shown in <Picture 2>. The camera, table and lighting remain fixed throughout.
overall_soundscape: A metallic click, a wooden creak and a soft stop.
non_diegetic_music: N/A
```

## 多参考 / Multiple references · Ref2V

```text
subject_definitions: <Picture 1> shows an adult dancer. <Picture 2> shows an empty seaside terrace.
summary: A 5.17-second full-body shot of the dancer rehearsing on the terrace.
retention_analysis: Preserve the hairstyle, face and blue outfit from <Picture 1>. Use the pale floor, white rail and sea horizon from <Picture 2>. Replace the original indoor background.
detailed_description: [Shot 1] The dancer steps to the left, extends both arms and turns toward the water. The horizon remains level behind the rail. Wind lifts the edge of the blue skirt as the dancer settles.
overall_soundscape: Light footsteps, fabric moving and waves below the terrace.
non_diegetic_music: N/A
```
