// Umformen: einen Satz nach Auftrag umformen (Zeit, Passiv, Konnektor …) und frei tippen.
import { render as schreiben } from './schreiben.js';

export const render = (box, item, done) => schreiben(box, item, done);
