import QtQuick 2.15
import QtQuick.Controls 2.15
import QtQuick.Layouts 1.15
import "Theme.js" as Theme
import "components"

ApplicationWindow {
    id: window
    width: 1280
    height: 900
    visible: true
    title: "Physical Modeling Synth"
    color: Theme.bg

    Column {
    anchors.fill: parent
        anchors.margins: 20
        spacing: 20

        Text {
            text: "Physical Modeling Synth"
            font.pixelSize: 24
            font.family: "Inter"
            color: Theme.text
            horizontalAlignment: Text.AlignHCenter
            width: parent.width
        }

        AtomView {
            anchors.horizontalCenter: parent.horizontalCenter
        }

        Row {
            anchors.horizontalCenter: parent.horizontalCenter
            spacing: 20
            Knob { }
            Knob { }
            Knob { }
            Knob { }
            Knob { }
            Knob { }
        }

        XYPad {
            anchors.horizontalCenter: parent.horizontalCenter
        }

        Row {
            anchors.horizontalCenter: parent.horizontalCenter
            spacing: 20
            ArcSlider { }
            ArcSlider { }
            TogglePill { anchors.verticalCenter: parent.verticalCenter }
        }
    }
}
