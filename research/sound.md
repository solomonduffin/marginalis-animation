# Sound: catalogue and cue sheet

131 recordings are in `audio/raw/` (not in git): 119 cleared for the film, 12 on hold as `refonly`. Sources, licences and measurements are in `research/sources/sound.jsonl`. The timed cue list is `research/sound_cues.json`: film start and end, file, in-point, gain, fades. Every excerpt in it was cut and measured; none is silent or too short.

**How this was checked.** I cannot hear. Every file was decoded and measured with ffmpeg (EBU R128), tagged by an audio classifier (AST, AudioSet), and the main ones were viewed as spectrograms (`research/sheets/sound_spec1` to `5.jpg`). That confirms what is playing, not whether it is beautiful. A person must listen before anything is locked.

## Read first
1. **Two licence lanes that do not mix.** Setting music to picture counts as an adaptation under Creative Commons, so ShareAlike applies to the whole film. BY-SA and BY-NC-SA cannot both be satisfied by one film. The cue list uses only the **NC lane**: public domain, CC0, BY, BY-NC, BY-NC-SA. Release the film as **CC BY-NC-SA 4.0**. Files marked **SA** below break this lane, so use them only if the BY-NC-SA files go. This is my reading, not legal advice.
2. **Freesound is on hold.** Eleven previews were fetched before I saw that freesound.org's robots.txt refuses automated agents. I stopped. They are logged as `refonly`, and no cue uses them. The licences (CC BY 4.0, CC0, BY-NC) are fine, and Kyster's medieval band is worth having: a person can download the originals from the logged pages, then switch `use` to `film`.
3. **Commons is pending.** 26 chosen files are listed in `research/sound_pending.jsonl`, with the NC-lane ones first. Commons was rate-limiting us and asked for a 10 minute pause. Later, when no other job is using Commons, run `python tools/fetch_audio.py --list research/sound_pending.jsonl`. It stops itself when told to wait and skips what is done. Most wanted: `sfx_growing_plants_squelch` (squeezed sponge: the snail, and vines growing), `bell_sleigh` and `bell_tiny_jingles` (cap bells), `vox_dies_irae`.
4. **Field recordings of players** carry the recordist's licence. Only the hurdy-gurdy page also states the player's permission. "Public domain (uploader mark)" means the uploader declared it.
5. **Voices.** The old USC effects tapes often start with a spoken slate. Seconds to avoid are in each log entry's `notes`.

## Keepers
In and out are seconds in the file. Scenes in the last column.

### Music and instruments
| File | What | LUFS / peak | Licence | Best part | Scenes |
|---|---|---|---|---|---|
| mus_strela_do_dia | Cantiga 100, 13th c., winds and plucked strings, no voice found | -10.9 / +1.0 | BY-NC-SA | 4-24 theme; 90-118 high flute | 02, 18: **Fool theme** |
| mus_branle_chandelier_chevaux | Arbeau branles, folk band with bagpipe | -9.4 / +0.4 | BY-NC-SA 2.0 FR | 52-110 full band | 05 |
| mus_biniou_bombarde | Breton bombarde (a shawm) and small pipes, outdoors | -19.6 / -9.7 | PD | 40-120 | 10 |
| mus_bagpipe_carnival | Bagpipe in a carnival park | -21.7 / -10.2 | PD | 5-78 | 11 |
| mus_hurdy_gurdy_brittany | Hurdy-gurdy in a bar, talk behind | -16.0 / -0.9 | PD | 13-24 | 10 spare |
| mus_cantiga_31 | Cantiga 31, flute, fiddle, probably a voice from about 0:55 | -18.0 / -3.2 | BY-NC-SA | 8-52 before the voice | 18 spare |
| mus_organ_haarlem | Mueller organ in the nave, piece not named | -20.3 / -0.1 | PD | 204-214 huge swell | 07 spare |
| inst_shawm_handmade | One shawm, long bent notes | -11.7 / +0.3 | PD | 3.8-19 | 12 |
| perc_palermo_procession_drums | Slow Easter procession drums | -21.4 / -0.1 | PD | 5-160 | 06, 08 |
| perc_jack_in_the_green_drums | Folk procession drums in a narrow street | -23.9 / -1.8 | PD | 15-45 | 10, 12 |
| perc_gong_crescendo, perc_gong_hit | Gong roll that swells and dies; one stroke | -27.0 | CC0 | 12-33, top at 19; 0.25-14 | 09, 12 |
| perc_castle_drum_corps | Massed drums on a castle terrace, distorted | -9.2 / -0.1 | **SA** | any | spare |
| mus_bagpipes_vianden | Several pipes at a medieval festival | -8.9 / +0.4 | **SA** | 0-48 | spare |
| inst_organ_tuning_reykjavik, _dortmund | Single organ notes held for minutes | -22.2, -16.7 | **SA** | Dortmund 14-125 | spare drones |

### Voices (Latin or Greek)
| File | What | LUFS / peak | Licence | Best part | Scenes |
|---|---|---|---|---|---|
| vox_perotin_deus_misertus | Four-part Notre Dame organum | -15.3 / -1.3 | BY-NC-SA | 16-44 | 07 |
| vox_dufay_ave_regina | Dufay, small choir, lossless | -20.5 / -3.1 | BY-NC | 64-108, 120-148 | 13 |
| vox_ockeghem_alma | Ockeghem, low and dark, lossless | -23.1 / -5.5 | BY-NC | 45-70 | 13 spare |
| vox_alma_redemptoris_plainchant | Plainchant, lossless, very exposed | -24.5 / -6.1 | BY-NC | 0-28 | 04 |
| vox_machaut_kyrie, _agnus, _sanctus | Messe de Nostre Dame, choir | -19.9 to -22.3 | BY-NC-SA | Kyrie 28-108 | 12, 07 spare |

### Drones
| File | What | Licence | Best part | Scenes |
|---|---|---|---|---|
| drone_singing_bowl_e | Bowl in E, 21 cents flat | CC0 | 20-32, 96-104 | 04, 13 |
| drone_aeolian_harp | Wind harp in a desert | BY-NC-SA | 0-60 | 14 |
| drone_waterphone_river | Strings played by a river | BY-NC | 60-110 | 15 |
| drone_egea_cycle08, _01, _04 | Processed hurdy-gurdy | BY-NC | 08: 60-90 | 16 |
| drone_low_rumble | Seven takes of sub rumble with gaps | CC0 | 70-96 | 09 |
| amb_wind_singing | Wind that sings like a theremin | CC0 | 0.5-14 | 04 |

### Effects (nearly all CC0, USC archive)
| Need | File and best part |
|---|---|
| Book | sfx_wood_creaks_light 6-20, sfx_heavy_leather_wood 7-9.2, sfx_pages_turning 0.9-7.5, sfx_large_wood_set_down hits at 7.08, 11.04 |
| Rip | sfx_paper_rips 7.4-7.9 and 9.6-10.3. Only two short rips: layer with synthesis |
| Paper land | sfx_heavy_cloth_shake 30-90, sfx_paper_heavy_crumple, sfx_sheet_movement 3-7 |
| Building | sfx_chisel_mallet (even strokes, good for a rhythm), sfx_tools_on_stone 2-11, sfx_hammer_nails 15-40, sfx_blacksmith_anvil, sfx_wood_pulley 19-32, sfx_stone_on_stone |
| Bells | bell_village_bastendorf (quarters at 4.0, 6.1, 8.2, 10.3, then the hour; last stroke 38.3, free ring to 58), bell_glass strike at 0.17, bell_many_church, bell_carlisle_cathedral |
| Valley | sfx_skylark_malton (superb but -46 LUFS: high-pass at 1.5 kHz and raise), sfx_river_lowther, sfx_river_gentle, sfx_sheep_bells, sfx_rooster |
| Crowd | amb_medieval_market_vic (real medieval fair, ox horns), amb_crowd_oohs_ahs, amb_crowd_low_murmur, amb_crowd_whispers 3-20 |
| Marching | sfx_marching_slow: a step every 0.615 s (97.6 a minute) |
| Monsters | sfx_demons_scream (repeats about every 5 s, use one pass), sfx_creature_chatter, sfx_cat_meows, sfx_cow_horn, sfx_battering_ram |
| Sky | sfx_thunder_long_ring, sfx_thunder_distant, amb_wind_desolate, amb_wind_changing_tones, amb_wind_voices |

**Skip:** mus_tourdion_vvs, mus_spectaculum_vvs, mus_cantiga_23_chasma (sound sequenced), sfx_stone_carving_workshop (hum and talk), sfx_mud_severn (only rumble).

## Cue sheet
Times are from the treatment. In-points and gains are in `sound_cues.json`. Levels aim at music -20, effects -22, beds -32 LUFS. Finish the mix at -16 LUFS, -1 dBTP.

**One key.** Home is **G**, the centre of the Fool theme. The flood jumps to **B flat**, the shared key of both bagpipe cues. Raise the bowl by 3.21 semitones to sit on G. The last scene returns to G.

| Scene | Time | Music | Effects | Moment to hit |
|---|---|---|---|---|
| 01 | 0:00-0:08 | none | candle, boards creak, leather, leaves | birds arrive before the picture does, 0:06.5 |
| 02 | 0:08-0:27 | Fool theme | skylark, sheep, river, then hammers | snail squelch; one Marotte bell |
| 03 | 0:27-0:38 | theme stops mid-phrase | wind in trees, tonal wind, owl | low-pass closes as trees close |
| 04 | 0:38-0:58 | far plainchant, singing wind, bowl | glass bell at the touch, 0:46 | 24 fps thing: dry sine cluster, a third of a second, no reverb |
| 05 | 0:58-1:14 | branle, full band | cock crow, village bell, fair, "ooh" | crowd drops out as the crown is offered |
| 06 | 1:14-1:34 | the branle locked to a grid, Palermo drums | houses click as stone, marching | everything lands on 0.615 s; house squashed, 1:28 |
| 07 | 1:34-1:54 | Perotin organum | anvil, chisels, pulleys, wind with height, bells | all music cut as the Marotte falls: wind and one small bell, falling |
| 08 | 1:54-2:12 | low drums only | marching, whispers | total silence for the gilding, half a second |
| 09 | 2:12-2:34 | rumble, gong swell | torch, two rips, thunder | gong peaks on the puncture, 2:24; 0.3 s of nothing, then the rip |
| 10 | 2:34-2:52 | bombarde and pipes, street drums | demons, cat, chatter, hooves | first beat of 2:34 |
| 11 | 2:52-3:10 | carnival bagpipe | horn, ram, swords | snail squelch answers the ram |
| 12 | 3:10-3:34 | shawm and drums, hard stop, gong, far Machaut | nothing | the stop, 3:18 |
| 13 | 3:34-3:54 | Dufay over the bowl | slow wings | no low end at all |
| 14 | 3:54-4:14 | wind harp, storm bed | boulder at half speed | sub drop on the break from the page |
| 15 | 4:14-4:34 | river strings | cloth and paper at half speed | valley birds, pitched down two octaves |
| 16 | 4:34-5:04 | synthesised, over processed hurdy-gurdy | none | the theme as pure sines; hard cut at 5:02 |
| 17 | 5:04-5:32 | silence | room tone, bell at about 5:16, pen from 5:26 | hold 12 s before the bell |
| 18 | 5:32-6:00 | theme returns with flute | skylark, river, sheep, children | the pipe drone returns, now in tune |
| 19 | 6:00-6:20 | none, then the bell | candle, leaves, boards shut 6:14 | last stroke at 6:16.7, rings on over black |

## Make in code
- **The Marotte's bell.** It must be ours, one sound, always the same: 4 to 6 decaying partials near 2.1, 4.4, 5.7 and 7.9 kHz, 0.6 s, plus a wooden tick. No tiny solo bell I could fetch was clean enough.
- **Cap bells.** Random grains of the same partials, driven by the Fool's motion.
- **Snail.** Filtered noise with quick downward resonances, until the sponge recording arrives.
- **The perfect circle.** Rubbed-glass glide that closes into a pure fifth, G and D. Wobbly version in 17.
- **Geometer and the 24 fps intrusions.** Additive sines on whole-number ratios, dry, no attack noise. Point, wave, surface: one sine, then a series, then a dense spectrum.
- **Choir cluster for 12.** Granular freeze of `vox_dufay_ave_regina`, stacked by semitones. No open cluster recording was found.
- **Bowed cymbal.** Reversed `perc_gong_crescendo` with a 2 to 9 kHz resonant sweep.
- **The rip.** The two real rips, plus noise bursts and sub drop, stereo spreading outward.
- **Grid march of 06.** Slice the branle and quantise it to 0.615 s.
- **Sub drones, room tone, light shimmer, page whooshes.**
