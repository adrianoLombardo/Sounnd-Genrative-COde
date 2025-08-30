import QtQuick 2.15
import QtQuick.Controls 2.15
import "../Theme.qml" as Theme

Switch {
    id: root
    width: 40
    height: 20
    indicator: Rectangle {
        width: 40
        height: 20
        radius: 10
        color: root.checked ? Theme.teal : Theme.border
        Rectangle {
            width: 18
            height: 18
            radius: 9
            anchors.verticalCenter: parent.verticalCenter
            x: root.checked ? parent.width - width - 1 : 1
            color: Theme.panel
            border.color: Theme.text
        }
    }
    background: Rectangle { color: "transparent" }
}
