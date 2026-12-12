package com.gow3.android.feature.mods

// SPDX-License-Identifier: GPL-2.0-or-later
// Based on gow3_android by zFitness (https://github.com/zFitness/gow3_android).
// dmc4-android-cheats: the launcher's Cheat tab (CheatScreen_dmc4.kt, written by dmc4_launcher.py from dmc4_cheats_tab.kt),
// after Sengoku Basara's (bsr_cheats_tab.kt). The cheat sites are Weysincha's GoldHEN cheats for CUSA01708 v01.00
// (GoldHEN_Cheat_Repository); the runtime (probe.c, dmc4-android-cheats) installs them at every start, all off.
//   gow3data/cheats.state       godmode, onehit, orbs, souls, dt, royal = 0|1; read again every 300 ms, so the in-game
//                               menu changes them live. dmc.ini dmc4_cheats=0 leaves them out.
// Single player, offline only.

import com.gow3.android.core.settings.Gow3Settings
import com.gow3.android.data.Gow3Data
import com.gow3.android.ui.components.ActionButton
import com.gow3.android.ui.components.LauncherColors
import com.gow3.android.ui.components.ScreenColumn
import com.gow3.android.ui.components.SectionLabel

import androidx.compose.foundation.BorderStroke
import androidx.compose.foundation.layout.Arrangement
import androidx.compose.foundation.layout.Column
import androidx.compose.foundation.layout.Spacer
import androidx.compose.foundation.layout.Row
import androidx.compose.foundation.layout.fillMaxWidth
import androidx.compose.foundation.layout.padding
import androidx.compose.foundation.shape.RoundedCornerShape
import androidx.compose.material3.Surface
import androidx.compose.material3.Text
import androidx.compose.runtime.Composable
import androidx.compose.runtime.LaunchedEffect
import androidx.compose.runtime.getValue
import androidx.compose.runtime.mutableStateOf
import androidx.compose.runtime.remember
import androidx.compose.runtime.rememberCoroutineScope
import androidx.compose.runtime.setValue
import androidx.compose.ui.Modifier
import androidx.compose.ui.platform.LocalContext
import androidx.compose.ui.text.font.FontWeight
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import java.io.File
import kotlinx.coroutines.Dispatchers
import kotlinx.coroutines.launch
import kotlinx.coroutines.withContext

/** The cheats' state file the runtime watches (gow3data/cheats.state). */
internal object Dmc4Cheats {
    val KEYS = listOf("godmode", "onehit", "orbs", "souls", "dt", "royal")
    fun stateFile(context: android.content.Context): File = File(Gow3Data.root(context), "cheats.state")
}

@Composable
internal fun CheatScreen() {
    val context = LocalContext.current
    val scope = rememberCoroutineScope()
    var modes by remember { mutableStateOf(Dmc4Cheats.KEYS.associateWith { 0 }) }
    var busy by remember { mutableStateOf(true) }
    var message by remember { mutableStateOf<String?>(null) }

    LaunchedEffect(Unit) {
        withContext(Dispatchers.IO) {
            val state = Gow3Settings.read(Dmc4Cheats.stateFile(context))
            modes = Dmc4Cheats.KEYS.associateWith { k -> state[k]?.toIntOrNull()?.coerceIn(0, 1) ?: 0 }
        }
        busy = false
    }

    fun saveMode(key: String, value: Int) {
        if (busy || modes[key] == value) return
        busy = true
        scope.launch {
            val ok = withContext(Dispatchers.IO) {
                runCatching { Gow3Settings.update(Dmc4Cheats.stateFile(context), mapOf(key to value.toString())) }
                    .getOrDefault(false)
            }
            if (ok) { modes = modes + (key to value); message = null } else message = "Could not save the cheat."
            busy = false
        }
    }

    ScreenColumn {
        SectionLabel("CHEAT")
        Text("Single player only. Changes apply at once, also while playing (in-game menu, Cheat tab).",
            color = LauncherColors.textMuted, fontSize = 12.sp, lineHeight = 17.sp)
        CheatCard("Infinite Health", "Your character takes no damage. Enemies are not affected.") {
            Choices(listOf("OFF", "ON"), modes["godmode"] ?: 0) { saveMode("godmode", it) }
        }
        CheatCard("1 Hit Kill", "Every hit that does damage takes an enemy's HP to zero.") {
            Choices(listOf("OFF", "ON"), modes["onehit"] ?: 0) { saveMode("onehit", it) }
        }
        CheatCard("Infinite Red Orbs", "Red Orbs go to 9,999,999 the next time you pick one up.") {
            Choices(listOf("OFF", "ON"), modes["orbs"] ?: 0) { saveMode("orbs", it) }
        }
        CheatCard("Infinite Proud Souls", "Proud Souls go to 999,999 the next time you earn some (end of a fight " +
            "or a mission).") {
            Choices(listOf("OFF", "ON"), modes["souls"] ?: 0) { saveMode("souls", it) }
        }
        CheatCard("Infinite Devil Trigger", "The Devil Trigger gauge stays full, also while the Trigger is on.") {
            Choices(listOf("OFF", "ON"), modes["dt"] ?: 0) { saveMode("dt", it) }
        }
        CheatCard("Infinite Royal Guard", "Dante's Royal Guard gauge stays full.") {
            Choices(listOf("OFF", "ON"), modes["royal"] ?: 0) { saveMode("royal", it) }
        }
        message?.let { Text(it, color = LauncherColors.textMuted, fontSize = 12.sp) }
        Text("Cheat sites by Weysincha (GoldHEN Cheat Repository); the switches after Sengoku Basara's (B4S-Android, " +
            "GPL-2.0-or-later).", color = LauncherColors.textMuted, fontSize = 10.sp)
    }
}

@Composable
private fun CheatCard(title: String, description: String, content: @Composable () -> Unit) {
    Surface(color = LauncherColors.surface, shape = RoundedCornerShape(12.dp),
        border = BorderStroke(1.dp, LauncherColors.gold.copy(alpha = 0.35f))) {
        Column(Modifier.fillMaxWidth().padding(14.dp), verticalArrangement = Arrangement.spacedBy(6.dp)) {
            Text(title, color = LauncherColors.textPrimary, fontSize = 14.sp, fontWeight = FontWeight.SemiBold)
            Text(description, color = LauncherColors.textMuted, fontSize = 11.sp, lineHeight = 15.sp)
            content()
        }
    }
}

@Composable
private fun Choices(labels: List<String>, selected: Int, perRow: Int = labels.size, onChoose: (Int) -> Unit) {
    Column(verticalArrangement = Arrangement.spacedBy(8.dp)) {
        labels.withIndex().chunked(perRow).forEach { row ->
            Row(horizontalArrangement = Arrangement.spacedBy(8.dp)) {
                row.forEach { (i, label) ->
                    val on = i == selected
                    ActionButton(if (on) "● $label" else label, primary = on, modifier = Modifier.weight(1f)) {
                        onChoose(i)
                    }
                }
                repeat(perRow - row.size) { Spacer(Modifier.weight(1f)) } // the last row keeps the column widths
            }
        }
    }
}
