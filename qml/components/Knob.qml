import QtQuick 2.15
import QtQuick.Controls 2.15
import "../Theme.qml" as Theme

Item {
    id: root
    property real value: 50
    property real min: 0
    property real max: 100
    property real step: 1

    width: 80
    height: 80

    Rectangle {
        id: circle
        anchors.fill: parent
        radius: width / 2
        color: Theme.panel
        border.color: Theme.border
        Text {
            anchors.centerIn: parent
            text: Math.round(root.value)
            font: Theme.defaultFont
            color: Theme.text
        }
    }

    MouseArea {
        anchors.fill: parent
        property real lastY
        onPressed: lastY = mouse.y
        onPositionChanged: {
            var dy = mouse.y - lastY
            lastY = mouse.y
            root.value = Math.min(root.max, Math.max(root.min, root.value - dy * root.step))
        }
        onDoubleClicked: root.value = (root.min + root.max) / 2
        cursorShape: Qt.SizeVerCursor
    }
}
