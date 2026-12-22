import React from 'react';
import { Stage } from './chrome';
import { Person } from './figures';
import * as K from './kit';
import { SCENE_PLAN, ScenePlan } from './data';
const { mouthOpen, useT, breathe, blinkAt, RoomDay, RoomLiving, RoomNight } = K;
type SP = K.SP;
const O = K.O;

// Female character preset (template had none): saree, bun, optional grey hair + glasses
const Woman: React.FC<{ x: number; y: number; s?: number; flip?: boolean; saree: string; blouse: string;
  hair: string; skin?: string; mouth?: boolean; sad?: boolean; smile?: boolean; blink?: boolean;
  glasses?: boolean; bob?: number }> = (p) => {
  const s = p.s ?? 1, skin = p.skin ?? '#A86D40';
  return (
    <g transform={`translate(${p.x},${p.y + (p.bob ?? 0)}) scale(${p.flip ? -s : s},${s})`}>
      <path d="M-52 210 L-30 -150 Q0 -178 34 -150 L58 210 Q0 228 -52 210Z" fill={p.saree} stroke={O} strokeWidth={4} />
      <path d="M-30 -150 L58 60 L58 110 L-44 -60Z" fill={p.blouse} opacity={0.55} />
      <path d="M-46 190 Q0 206 52 190" stroke="#00000030" strokeWidth={4} fill="none" />
      <ellipse cx={-18} cy={216} rx={30} ry={11} fill="#6b4a32" stroke={O} strokeWidth={3} />
      <ellipse cx={30} cy={216} rx={30} ry={11} fill="#6b4a32" stroke={O} strokeWidth={3} />
      <rect x={-13} y={-196} width={27} height={42} rx={10} fill={skin} stroke={O} strokeWidth={4} />
      <circle cx={2} cy={-238} r={56} fill={skin} stroke={O} strokeWidth={4} />
      <circle cx={-46} cy={-262} r={22} fill={p.hair} stroke={O} strokeWidth={3} />
      <path d="M-54 -246 Q-50 -306 6 -302 Q56 -298 56 -248 Q30 -276 -14 -270 Q-42 -266 -54 -246Z" fill={p.hair} stroke={O} strokeWidth={3} />
      <path d="M-54 -246 Q-58 -180 -40 -150 L-18 -158 Q-34 -200 -30 -262Z" fill={p.hair} opacity={0.9} />
      {p.blink ? (
        <path d="M18 -244 Q30 -238 42 -244" stroke={O} strokeWidth={4} fill="none" strokeLinecap="round" />
      ) : (
        <><circle cx={30} cy={-244} r={12} fill="#fff" stroke={O} strokeWidth={3} /><circle cx={34} cy={-244} r={5.5} fill={O} /></>
      )}
      {p.sad
        ? <path d="M18 -262 L44 -272" stroke={O} strokeWidth={4} strokeLinecap="round" />
        : <path d="M20 -266 Q32 -274 44 -266" stroke={O} strokeWidth={4} fill="none" strokeLinecap="round" />}
      {p.glasses && <><circle cx={32} cy={-244} r={20} fill="#ffffff22" stroke={O} strokeWidth={3} /><path d="M12 -246 L-14 -252" stroke={O} strokeWidth={3} /></>}
      <circle cx={-16} cy={-228} r={5} fill="#E8B84A" stroke={O} strokeWidth={2} />
      {p.mouth ? <ellipse cx={52} cy={-208} rx={8} ry={11} fill="#3b1a14" />
        : p.smile ? <path d="M36 -210 Q50 -194 64 -212" stroke={O} strokeWidth={4} fill="none" strokeLinecap="round" />
        : p.sad ? <path d="M40 -204 Q50 -214 60 -204" stroke={O} strokeWidth={4} fill="none" strokeLinecap="round" />
        : <path d="M40 -210 Q50 -205 58 -211" stroke={O} strokeWidth={4} fill="none" strokeLinecap="round" />}
      <polyline points="6,-140 44,-92 92,-104" fill="none" stroke={O} strokeWidth={42} strokeLinecap="round" strokeLinejoin="round" />
      <polyline points="6,-140 44,-92 92,-104" fill="none" stroke={p.blouse} strokeWidth={34} strokeLinecap="round" strokeLinejoin="round" />
      <circle cx={92} cy={-104} r={21} fill={skin} stroke={O} strokeWidth={4} />
    </g>
  );
};

const Jar: React.FC<{ x: number; y: number; k?: number; label?: string }> = ({ x, y, k = 1, label }) => (
  <g transform={`translate(${x},${y}) scale(${k})`}>
    <rect x={-34} y={-70} width={68} height={96} rx={14} fill="#f3e2c2" stroke={O} strokeWidth={4} />
    <rect x={-34} y={-34} width={68} height={60} fill="#C8451E" opacity={0.85} />
    <circle cx={-14} cy={-8} r={11} fill="#8f2f12" /><circle cx={14} cy={6} r={10} fill="#a83a16" /><circle cx={2} cy={-24} r={9} fill="#7c280e" />
    <rect x={-38} y={-88} width={76} height={20} rx={8} fill="#2C483B" stroke={O} strokeWidth={3} />
    {label && <text y={44} textAnchor="middle" fontFamily="Hind" fontWeight={700} fontSize={19} fill="#2B1D14">{label}</text>}
  </g>
);

const Phone: React.FC<{ x: number; y: number; f: number }> = ({ x, y, f }) => (
  <g transform={`translate(${x},${y}) rotate(-6)`}>
    <rect x={-52} y={-96} width={104} height={192} rx={16} fill="#22284A" stroke={O} strokeWidth={4} />
    <rect x={-42} y={-82} width={84} height={150} rx={8} fill="#F6EFE8" />
    <Jar x={0} y={-6} k={0.72} />
    <rect x={-32} y={34} width={64} height={11} rx={5} fill="#cdbfa8" />
    <rect x={-32} y={52} width={44} height={11} rx={5} fill="#2C483B" opacity={0.7 + 0.3 * Math.sin(f / 8)} />
    <circle cx={0} cy={84} r={6} fill="#F6EFE8" />
  </g>
);

const Money: React.FC<{ x: number; y: number; f: number }> = ({ x, y, f }) => (
  <g transform={`translate(${x},${y})`}>
    {[0, 1, 2].map((i) => (
      <g key={i} transform={`translate(${i * 16 - 16},${-i * 13 + Math.sin(f / 10 + i) * 2}) rotate(${-8 + i * 7})`}>
        <rect x={-62} y={-30} width={124} height={60} rx={8} fill="#7fae7a" stroke={O} strokeWidth={3} />
        <circle r={17} fill="#a8cba2" stroke={O} strokeWidth={2.5} />
        <text y={8} textAnchor="middle" fontFamily="NSB" fontWeight={800} fontSize={22} fill="#2C483B">৳</text>
      </g>
    ))}
  </g>
);

const SELIM = { skin: '#9A6238', ear: '#8A5530', shirt: '#7d94a6', pants: '#3f6b4f', hair: '#15110e' };

const makeScene = (plan: ScenePlan): React.FC<SP> => ({ t0, dur }) => {
  const { f, t } = useT(t0);
  const chars = plan.chars.length ? plan.chars : ['nazma'];
  const xs = chars.length === 1 ? [270] : chars.length === 2 ? [150, 390] : [105, 270, 435];
  const speaking = (id: string) => mouthOpen(id, t);
  return (
    <Stage dur={dur}>
      {plan.bg === 0 ? <RoomLiving /> : plan.bg === 1 ? <RoomDay /> : <RoomNight f={f} />}
      {plan.prop === 'jar' && <><Jar x={86} y={300} k={0.95} /><Jar x={452} y={300} k={0.8} /><Jar x={270} y={238} k={0.62} /></>}
      {plan.prop === 'phone' && <Phone x={452} y={292} f={f} />}
      {plan.prop === 'money' && <Money x={270} y={262} f={f} />}
      {chars.map((id, i) => {
        const x = xs[i], flip = i === chars.length - 1 && chars.length > 1;
        const bob = breathe(f + i * 17, 1.4);
        if (id === 'selim')
          return <Person key={id} x={x} y={434 + bob} s={0.82} pose="stand" flip={flip} {...SELIM}
            blink={blinkAt(f + i * 31)} mouth={speaking(id)} />;
        if (id === 'baba')
          return <Person key={id} x={x} y={434 + bob} s={0.82} pose="stand" flip={flip}
            skin="#96603a" ear="#7d4f2e" shirt="#e8e2d4" pants="#5c4a38" hair="#cfcfcf"
            long lungi="#8a7a68" glasses mustache="#cfcfcf"
            blink={blinkAt(f + i * 31)} mouth={speaking(id)} />;
        if (id === 'shashuri')
          return <Woman key={id} x={x} y={428} s={0.82} flip={flip} saree="#e8e2d4" blouse="#8a7a68"
            hair="#cfcfcf" skin="#96603a" glasses blink={blinkAt(f + i * 31)} mouth={speaking(id)} bob={bob} />;
        return <Woman key={id} x={x} y={428} s={0.82} flip={flip} saree="#4a7a5c" blouse="#2C483B"
          hair="#1b140f" blink={blinkAt(f + i * 31)} mouth={speaking(id)} bob={bob} />;
      })}
      <rect x={60} y={648} width={420} height={30} rx={15} fill="#b5543a" opacity={0.3} />
    </Stage>
  );
};

export const SCENES = SCENE_PLAN.map((p) => ({ s: p.s, e: p.e, C: makeScene(p) }));
