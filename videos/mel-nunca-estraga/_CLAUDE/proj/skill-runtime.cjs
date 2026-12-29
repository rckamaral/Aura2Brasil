const fromSkill=require('node:module').createRequire("/home/user/Aura2Brasil/.claude/skills/directing-stickman-videos/package.json");
module.exports={canvas:fromSkill('@napi-rs/canvas'),acting:fromSkill('./scripts/b-acting.cjs'),staging:fromSkill('./scripts/b-staging.cjs'),b5:()=>import("file:///home/user/Aura2Brasil/.claude/skills/directing-stickman-videos/scripts/b5-caption-rig-kit.mjs")};
